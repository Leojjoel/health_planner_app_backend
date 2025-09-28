from django.contrib import admin
from .models import UserData, Meal, Workout

admin.site.register(UserData)
admin.site.register(Meal)
admin.site.register(Workout)