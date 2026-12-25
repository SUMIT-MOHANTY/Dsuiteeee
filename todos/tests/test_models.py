"""
Unit tests for the Todo model.

Tests cover:
- Todo creation with valid data
- String representation (__str__)
- Field defaults (completed=False, timestamps auto-set)
- toggle_complete() method
"""
from django.test import TestCase
from todos.models import Todo


class TodoModelTests(TestCase):
    """Test suite for the Todo model."""

    def test_todo_creation_with_title_only(self):
        """Test creating a Todo with just a title."""
        todo = Todo.objects.create(title='Test Todo')
        self.assertEqual(todo.title, 'Test Todo')
        self.assertEqual(todo.description, '')
        self.assertFalse(todo.completed)
        self.assertIsNotNone(todo.created_at)
        self.assertIsNotNone(todo.updated_at)

    def test_todo_creation_with_all_fields(self):
        """Test creating a Todo with all fields populated."""
        todo = Todo.objects.create(
            title='Complete Todo',
            description='This is a detailed description',
            completed=True
        )
        self.assertEqual(todo.title, 'Complete Todo')
        self.assertEqual(todo.description, 'This is a detailed description')
        self.assertTrue(todo.completed)

    def test_string_representation(self):
        """Test that __str__ returns the title."""
        todo = Todo.objects.create(title='My Todo Item')
        self.assertEqual(str(todo), 'My Todo Item')

    def test_completed_default_is_false(self):
        """Test that completed field defaults to False."""
        todo = Todo.objects.create(title='Default Test')
        self.assertFalse(todo.completed)

    def test_timestamps_auto_set(self):
        """Test that created_at and updated_at are auto-set."""
        todo = Todo.objects.create(title='Timestamp Test')
        self.assertIsNotNone(todo.created_at)
        self.assertIsNotNone(todo.updated_at)

    def test_toggle_complete_method(self):
        """Test the toggle_complete() method changes completed status."""
        todo = Todo.objects.create(title='Toggle Test', completed=False)
        todo.toggle_complete()
        self.assertTrue(todo.completed)
        
        todo.toggle_complete()
        self.assertFalse(todo.completed)

    def test_title_max_length(self):
        """Test that title field enforces max length of 200."""
        todo = Todo(title='x' * 200)
        # Should not raise validation error at max length
        from django.core.validators import MaxLengthValidator
        # Verify the field definition
        self.assertEqual(Todo._meta.get_field('title').max_length, 200)

    def test_description_blank_allowed(self):
        """Test that description can be blank."""
        todo = Todo(title='Blank Description Test', description='')
        # This should be valid
        self.assertEqual(todo.description, '')

    def test_ordering_by_created_at_desc(self):
        """Test that todos are ordered by created_at descending."""
        todo1 = Todo.objects.create(title='First')
        todo2 = Todo.objects.create(title='Second')
        todo3 = Todo.objects.create(title='Third')
        
        todos = list(Todo.objects.all())
        self.assertEqual(todos[0], todo3)  # Most recent first
        self.assertEqual(todos[1], todo2)
        self.assertEqual(todos[2], todo1)
