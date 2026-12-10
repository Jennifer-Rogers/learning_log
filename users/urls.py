"""To define URL patterns for users."""

from django.urls import path, include
from . import views

app_name = 'users'
urlpatterns = [
    # Add authentication urls.
    path('', include('django.contrib.auth.urls')),
    # Page for user registration.
    path('register/', views.register, name='register'),
]