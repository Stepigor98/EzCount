from django.shortcuts import redirect
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import FoodEntry


@require_POST
def reset_entries(request):
    FoodEntry.objects.filter(date=timezone.localdate()).delete()
    return redirect("index")
