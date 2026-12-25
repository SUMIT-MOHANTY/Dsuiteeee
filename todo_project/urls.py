"""
URL configuration for todo_project.

Includes:
    - Admin URLs at /admin/
    - Todo app URLs at /todos/
    - Root URL redirects to /todos/
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView


# Main URL patterns
urlpatterns = [
    path('admin/', admin.site.urls),
    path('todos/', include('todos.urls')),  # Added in Wave 3
    path('', RedirectView.as_view(url='/todos/', permanent=False), name='home'),
]