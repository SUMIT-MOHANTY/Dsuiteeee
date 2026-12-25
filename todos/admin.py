"""
Django Admin configuration for the Todo model.
"""
from django.contrib import admin
from .models import Todo


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    """Admin interface configuration for Todo model."""
    list_display = ['id', 'title', 'completed', 'created_at', 'updated_at']
    list_filter = ['completed', 'created_at', 'updated_at']
    search_fields = ['title', 'description']
    list_editable = ['completed']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']
