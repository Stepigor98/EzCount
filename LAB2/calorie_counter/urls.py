from django.urls import include, path


urlpatterns = [
    path("", include("food_diary.urls")),
]
