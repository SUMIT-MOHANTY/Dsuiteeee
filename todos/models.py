"""
Todo Model - Data Contract for Todo Application.

This model defines the data structure for all todo operations.
"""
from django.db import models


class Todo(models.Model):
    """
    Todo model representing a single todo item.
    
    Fields:
        - id: Primary key (auto-generated)
        - title: Short title of the todo (max 200 chars)
        - description: Detailed description (optional, blank allowed)
        - completed: Boolean status flag (default: False)
        - created_at: Timestamp when created
        - updated_at: Timestamp when last updated
    """
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Todo'
        verbose_name_plural = 'Todos'
        ordering = ['-created_at']

    def __str__(self):
        """Return the title as the string representation."""
        return self.title

    def toggle_complete(self):
        """Toggle the completed status of the todo."""
        self.completed = not self.completed
        self.save()
