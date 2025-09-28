from django.contrib.auth.models import User
from planner.models import UserData, Meal, Workout

def seed_data():
    # Create admin user
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'Admin12345!')

    # Clear existing meals and workouts
    Meal.objects.all().delete()
    Workout.objects.all().delete()

    # Vegetarian Meals
    vegetarian_meals = [
        {'name': 'Veggie Stir-fry', 'diet_type': 'Vegetarian', 'calories': 300, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Lentil Soup', 'diet_type': 'Vegetarian', 'calories': 350, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Chickpea Curry', 'diet_type': 'Vegetarian', 'calories': 400, 'portion_size': 1.0, 'allergens': 'Nuts'},
        {'name': 'Tofu Scramble', 'diet_type': 'Vegetarian', 'calories': 320, 'portion_size': 1.0, 'allergens': 'Soy'},
        {'name': 'Quinoa Veggie Bowl', 'diet_type': 'Vegetarian', 'calories': 380, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Spinach Dal', 'diet_type': 'Vegetarian', 'calories': 340, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Mushroom Risotto', 'diet_type': 'Vegetarian', 'calories': 420, 'portion_size': 1.0, 'allergens': 'Dairy'},
        {'name': 'Eggplant Parmesan', 'diet_type': 'Vegetarian', 'calories': 450, 'portion_size': 1.0, 'allergens': 'Dairy'},
        {'name': 'Sweet Potato Buddha Bowl', 'diet_type': 'Vegetarian', 'calories': 390, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Falafel Wrap', 'diet_type': 'Vegetarian', 'calories': 360, 'portion_size': 1.0, 'allergens': 'Gluten'},
        {'name': 'Vegetable Lasagna', 'diet_type': 'Vegetarian', 'calories': 430, 'portion_size': 1.0, 'allergens': 'Dairy,Gluten'},
        {'name': 'Black Bean Tacos', 'diet_type': 'Vegetarian', 'calories': 310, 'portion_size': 1.0, 'allergens': 'Gluten'},
        {'name': 'Stuffed Bell Peppers', 'diet_type': 'Vegetarian', 'calories': 370, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Cauliflower Fried Rice', 'diet_type': 'Vegetarian', 'calories': 290, 'portion_size': 1.0, 'allergens': 'Soy'},
        {'name': 'Zucchini Noodles with Pesto', 'diet_type': 'Vegetarian', 'calories': 330, 'portion_size': 1.0, 'allergens': 'Nuts'},
    ]

    # Non-Vegetarian Meals
    non_vegetarian_meals = [
        {'name': 'Grilled Chicken Salad', 'diet_type': 'Non-Vegetarian', 'calories': 350, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Chicken Breast with Rice', 'diet_type': 'Non-Vegetarian', 'calories': 450, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Salmon with Quinoa', 'diet_type': 'Non-Vegetarian', 'calories': 480, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Beef Stir-fry', 'diet_type': 'Non-Vegetarian', 'calories': 420, 'portion_size': 1.0, 'allergens': 'Soy'},
        {'name': 'Turkey Meatballs', 'diet_type': 'Non-Vegetarian', 'calories': 390, 'portion_size': 1.0, 'allergens': 'Gluten'},
        {'name': 'Shrimp Fried Rice', 'diet_type': 'Non-Vegetarian', 'calories': 410, 'portion_size': 1.0, 'allergens': 'Soy'},
        {'name': 'Grilled Fish Tacos', 'diet_type': 'Non-Vegetarian', 'calories': 360, 'portion_size': 1.0, 'allergens': 'Gluten'},
        {'name': 'Chicken Curry', 'diet_type': 'Non-Vegetarian', 'calories': 470, 'portion_size': 1.0, 'allergens': 'Dairy'},
        {'name': 'Pork Tenderloin with Veggies', 'diet_type': 'Non-Vegetarian', 'calories': 430, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Lamb Kebabs', 'diet_type': 'Non-Vegetarian', 'calories': 460, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Tuna Salad Wrap', 'diet_type': 'Non-Vegetarian', 'calories': 340, 'portion_size': 1.0, 'allergens': 'Gluten'},
        {'name': 'Chicken Alfredo', 'diet_type': 'Non-Vegetarian', 'calories': 500, 'portion_size': 1.0, 'allergens': 'Dairy,Gluten'},
        {'name': 'Beef Burger with Salad', 'diet_type': 'Non-Vegetarian', 'calories': 480, 'portion_size': 1.0, 'allergens': 'Gluten'},
        {'name': 'Cod with Lemon Herb Sauce', 'diet_type': 'Non-Vegetarian', 'calories': 370, 'portion_size': 1.0, 'allergens': ''},
        {'name': 'Duck Breast with Couscous', 'diet_type': 'Non-Vegetarian', 'calories': 490, 'portion_size': 1.0, 'allergens': 'Gluten'},
    ]

    # Workouts
    workouts = [
        {'name': 'Push-Ups', 'description': 'Standard push-ups to build chest and arm strength', 'intensity': 'Moderate', 'sets': 3, 'reps': 15},
        {'name': 'Squats', 'description': 'Bodyweight squats for leg and core strength', 'intensity': 'Moderate', 'sets': 3, 'reps': 20},
        {'name': 'Plank', 'description': 'Hold plank position to strengthen core', 'intensity': 'Moderate', 'sets': 3, 'reps': 30},  # seconds
        {'name': 'Burpees', 'description': 'Full-body exercise for cardio and strength', 'intensity': 'High', 'sets': 3, 'reps': 10},
        {'name': 'Deadlifts', 'description': 'Weighted deadlifts for back and leg strength', 'intensity': 'High', 'sets': 3, 'reps': 8},
        {'name': 'Sprints', 'description': '30-second sprints with 30-second rest', 'intensity': 'High', 'sets': 5, 'reps': 1},
    ]

    # Seed meals
    for meal in vegetarian_meals + non_vegetarian_meals:
        Meal.objects.create(**meal)

    # Seed workouts
    for workout in workouts:
        Workout.objects.create(**workout)

    print(f"Seeded {Meal.objects.count()} meals and {Workout.objects.count()} workouts")

if __name__ == '__main__':
    seed_data()