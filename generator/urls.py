from django.urls import path
from . import views

# Define URL patterns for your app
urlpatterns = [
    # Maps the root URL of your app to the generate_youtube_title view
    path('', views.generate_youtube_title, name='generate_youtube_title'),
]

