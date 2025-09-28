from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import UserData, Meal, Workout
import json
import random
import math

@csrf_exempt
def register(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        email = data.get('email', '')
        if User.objects.filter(username=username).exists():
            return JsonResponse({'error': 'Username already exists'}, status=400)
        user = User.objects.create_user(username=username, password=password, email=email)
        UserData.objects.create(user=user)
        return JsonResponse({'status': 'success'}, status=200)
    return JsonResponse({'error': 'Invalid method'}, status=405)

@csrf_exempt
def login(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            profile = UserData.objects.get(user=user).__dict__
            profile.pop('_state', None)
            return JsonResponse({'status': 'success', 'profile': profile, 'username': username}, status=200)
        return JsonResponse({'error': 'Invalid credentials'}, status=400)
    return JsonResponse({'error': 'Invalid method'}, status=405)

@csrf_exempt
def calculate(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username')
        weight = float(data.get('weight'))
        height = float(data.get('height'))
        age = int(data.get('age'))
        gender = data.get('gender')
        goal = data.get('goal')
        meals_per_day = int(data.get('meals_per_day'))
        activity_level = data.get('activity_level')
        preference = data.get('preference')
        allergens = data.get('allergens', '')

        # Calculate BMI
        bmi = weight / ((height / 100) ** 2)
        bmi_category = 'Underweight' if bmi < 18.5 else 'Normal' if bmi < 25 else 'Overweight' if bmi < 30 else 'Obese'

        # Calculate BMR (Mifflin-St Jeor Equation)
        if gender == 'Male':
            bmr = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * height - 5 * age - 161

        # Calculate TDEE
        activity_multipliers = {'Sedentary': 1.2, 'Moderate': 1.55, 'Active': 1.725}
        tdee = bmr * activity_multipliers.get(activity_level, 1.55)

        # Adjust calories based on goal
        if goal == 'Lose':
            calories = tdee * 0.8
        elif goal == 'Gain':
            calories = tdee * 1.2
        else:
            calories = tdee

        # Calculate macronutrients (30% protein, 40% carbs, 30% fats)
        protein = (calories * 0.30) / 4  # g
        carbs = (calories * 0.40) / 4   # g
        fats = (calories * 0.30) / 9    # g

        # Filter meals by diet preference and allergens
        if preference == 'Vegetarian':
            meals = Meal.objects.filter(diet_type='Vegetarian')
        else:
            meals = Meal.objects.filter(diet_type__in=['Vegetarian', 'Non-Vegetarian'])

        allergen_list = allergens.split(',') if allergens else []
        if allergen_list:
            meals = meals.exclude(allergens__in=allergen_list)

        # Select meals to match calorie needs
        target_calories_per_meal = calories / meals_per_day
        meals = list(meals)
        selected_meals = []
        total_calories = 0
        random.shuffle(meals)
        for meal in meals:
            if len(selected_meals) < meals_per_day:
                if abs(total_calories + meal.calories - calories) <= abs(total_calories - calories):
                    selected_meals.append(meal)
                    total_calories += meal.calories
            else:
                break

        if not selected_meals:
            return JsonResponse({'error': 'No suitable meals found'}, status=400)

        meal_plan = "\n".join([f"{meal.name} ({meal.calories} kcal, {meal.portion_size} portion)" for meal in selected_meals])

        # Generate workout plan
        workout_intensity = {
            'Lose': 'High',
            'Gain': 'High',
            'Maintain': 'Moderate'
        }.get(goal, 'Moderate')
        workouts = Workout.objects.filter(intensity=workout_intensity)
        workout_plan = "\n".join([f"{w.name}: {w.description} ({w.sets} sets, {w.reps} reps)" for w in workouts[:3]])

        # Save user data
        try:
            user = User.objects.get(username=username)
            user_data, created = UserData.objects.get_or_create(user=user)
            user_data.weight = weight
            user_data.height = height
            user_data.age = age
            user_data.gender = gender
            user_data.goal = goal
            user_data.activity_level = activity_level
            user_data.diet_preference = preference
            user_data.allergens = allergens
            user_data.save()
        except User.DoesNotExist:
            return JsonResponse({'error': 'User not found'}, status=400)

        return JsonResponse({
            'bmi': round(bmi, 2),
            'bmi_category': bmi_category,
            'diet': f"{preference}, ~{int(calories)} cal/day",
            'macros': f"Protein: {int(protein)}g, Carbs: {int(carbs)}g, Fats: {int(fats)}g",
            'meal_plan': meal_plan,
            'workout_plan': workout_plan
        }, status=200)
    return JsonResponse({'error': 'Invalid method'}, status=405)