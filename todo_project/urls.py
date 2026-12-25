"""
URL configuration for todo_project.
"""
from django.contrib import admin
from django.urls import path

# Main URL patterns
# App URLs will be included in Wave 3
urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', include('todos.urls')),  # To be added in Wave 3
]
