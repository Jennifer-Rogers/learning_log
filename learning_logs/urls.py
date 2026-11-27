"""Sets the URL structures for learning_logs."""

from django.urls import path

from . import views

app_name = 'learning_logs'
urlpatterns = [
    # For Home Page
    path('', views.index, name='index'),
    # Topics page.
    path('topics/', views.topics, name='topics'),
    # Page for single topic.
    path('topics/<int:topic_id>/', views.topic, name='topic'),
]