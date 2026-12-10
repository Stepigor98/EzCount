from django.shortcuts import render
from django.utils import timezone

from .models import FoodEntry


def index(request, form=None):
    today = timezone.localdate()
    entries = list(FoodEntry.objects.filter(date=today).order_by("id"))
    return render(request, "food_diary/index.html", {
        "entries": entries,
        "total": sum(entry.calories for entry in entries),
        "form": form,
    })
