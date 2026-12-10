from django.urls import path

from .add_entry import add_entry
from .reset_entries import reset_entries
from .views import index


urlpatterns = [
    path("", index, name="index"),
    path("add/", add_entry, name="add_entry"),
    path("reset/", reset_entries, name="reset_entries"),
]
