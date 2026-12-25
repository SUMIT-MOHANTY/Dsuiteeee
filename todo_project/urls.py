"""
URL configuration for todo_project.

Includes:
    - Admin URLs at /admin/
    - Todo app URLs at /todos/
"""
from django.contrib import admin
from django.urls import path, include


# Main URL patterns
urlpatterns = [
    path('admin/', admin.site.urls),
    path('todos/', include('todos.urls')),  # Added in Wave 3
]
