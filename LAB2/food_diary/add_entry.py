from django import forms
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from .models import FoodEntry
from .views import index


class FoodEntryForm(forms.ModelForm):
    class Meta:
        model = FoodEntry
        fields = ["name", "calories"]


@require_POST
def add_entry(request):
    form = FoodEntryForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect("index")
    return index(request, form)
