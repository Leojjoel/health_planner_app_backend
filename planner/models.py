from django.db import models
from django.contrib.auth.models import User

class UserData(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    weight = models.FloatField(null=True, blank=True)
    height = models.FloatField(null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, blank=True)
    goal = models.CharField(max_length=20, blank=True)
    activity_level = models.CharField(max_length=20, blank=True)
    diet_preference = models.CharField(max_length=20, blank=True)
    allergens = models.TextField(blank=True)

    def __str__(self):
        return self.user.username

class Meal(models.Model):
    name = models.CharField(max_length=100)
    diet_type = models.CharField(max_length=50)
    calories = models.IntegerField()
    portion_size = models.FloatField()
    allergens = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

class Workout(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    intensity = models.CharField(max_length=20)  # Low, Moderate, High
    sets = models.IntegerField()
    reps = models.IntegerField()

    def __str__(self):
        return self.name