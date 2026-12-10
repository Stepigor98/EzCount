from django.db import models
from django.utils import timezone


class FoodEntry(models.Model):
    name = models.CharField(max_length=100)
    calories = models.PositiveIntegerField()
    date = models.DateField(default=timezone.localdate)
