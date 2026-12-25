"""
Integration tests for Todo views.

Tests cover all CRUD operations:
- List view (GET /todos/) - 200 status
- Detail view (GET /todos/<id>/) - 200 status
- Create view (GET /todos/new/, POST /todos/new/) - 302 redirect after POST
- Update view (GET /todos/<id>/edit/, POST /todos/<id>/edit/) - 302 status
- Delete view (GET /todos/<id>/delete/, POST /todos/<id>/delete/) - 302 status
- 404 for non-existent todo
"""
from django.test import TestCase, Client
from django.urls import reverse
from todos.models import Todo


class TodoListViewTests(TestCase):
    """Tests for the TodoListView - list all todos."""

    def setUp(self):
        """Set up test data."""
        self.client = Client()
        self.todo1 = Todo.objects.create(title='First Todo', description='First desc')
        self.todo2 = Todo.objects.create(title='Second Todo', completed=True)

    def test_list_view_returns_200(self):
        """Test GET /todos/ returns 200."""
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)

    def test_list_view_uses_correct_template(self):
        """Test list view uses todo_list.html template."""
        response = self.client.get(reverse('todo_list'))
        self.assertTemplateUsed(response, 'todos/todo_list.html')

    def test_list_view_shows_all_todos(self):
        """Test list view context contains all todos."""
        response = self.client.get(reverse('todo_list'))
        self.assertIn('todo_list', response.context)
        self.assertEqual(len(response.context['todo_list']), 2)

    def test_list_view_orders_by_created_at_desc(self):
        """Test todos are ordered by created_at descending."""
        response = self.client.get(reverse('todo_list'))
        todos = list(response.context['todo_list'])
        self.assertEqual(todos[0].title, 'Second Todo')  # Most recent first
        self.assertEqual(todos[1].title, 'First Todo')


class TodoDetailViewTests(TestCase):
    """Tests for the TodoDetailView - view single todo."""

    def setUp(self):
        """Set up test data."""
        self.client = Client()
        self.todo = Todo.objects.create(title='Detail Test', description='Detail desc')

    def test_detail_view_returns_200(self):
        """Test GET /todos/<id>/ returns 200 for existing todo."""
        response = self.client.get(reverse('todo_detail', kwargs={'pk': self.todo.pk}))
        self.assertEqual(response.status_code, 200)

    def test_detail_view_uses_correct_template(self):
        """Test detail view uses todo_detail.html template."""
        response = self.client.get(reverse('todo_detail', kwargs={'pk': self.todo.pk}))
        self.assertTemplateUsed(response, 'todos/todo_detail.html')

    def test_detail_view_shows_todo_in_context(self):
        """Test detail view context contains the todo."""
        response = self.client.get(reverse('todo_detail', kwargs={'pk': self.todo.pk}))
        self.assertIn('todo', response.context)
        self.assertEqual(response.context['todo'].title, 'Detail Test')

    def test_detail_view_returns_404_for_nonexistent(self):
        """Test GET /todos/<id>/ returns 404 for non-existent todo."""
        response = self.client.get(reverse('todo_detail', kwargs={'pk': 9999}))
        self.assertEqual(response.status_code, 404)


class TodoCreateViewTests(TestCase):
    """Tests for the TodoCreateView - create new todo."""

    def setUp(self):
        """Set up test data."""
        self.client = Client()
        self.create_url = reverse('todo_create')
        self.valid_data = {
            'title': 'New Todo',
            'description': 'New description',
            'completed': False
        }

    def test_create_view_get_returns_200(self):
        """Test GET /todos/new/ returns 200."""
        response = self.client.get(self.create_url)
        self.assertEqual(response.status_code, 200)

    def test_create_view_uses_correct_template(self):
        """Test create view uses todo_form.html template."""
        response = self.client.get(self.create_url)
        self.assertTemplateUsed(response, 'todos/todo_form.html')

    def test_create_view_post_valid_data_redirects_302(self):
        """Test POST with valid data returns 302 redirect."""
        response = self.client.post(self.create_url, self.valid_data)
        self.assertEqual(response.status_code, 302)

    def test_create_view_post_valid_data_redirects_to_list(self):
        """Test POST redirects to todo_list."""
        response = self.client.post(self.create_url, self.valid_data, follow=False)
        self.assertRedirects(response, reverse('todo_list'), fetch_redirect_response=False)

    def test_create_view_post_creates_todo(self):
        """Test POST creates a new Todo in database."""
        initial_count = Todo.objects.count()
        self.client.post(self.create_url, self.valid_data)
        self.assertEqual(Todo.objects.count(), initial_count + 1)
        new_todo = Todo.objects.get(title='New Todo')
        self.assertEqual(new_todo.description, 'New description')
        self.assertFalse(new_todo.completed)

    def test_create_view_post_invalid_data_no_redirect(self):
        """Test POST with invalid data (missing title) does not redirect."""
        invalid_data = {
            'title': '',
            'description': 'Invalid todo',
        }
        response = self.client.post(self.create_url, invalid_data)
        self.assertEqual(response.status_code, 200)  # Stays on form page
        self.assertFalse(response.context['form'].is_valid())


class TodoUpdateViewTests(TestCase):
    """Tests for the TodoUpdateView - update existing todo."""

    def setUp(self):
        """Set up test data."""
        self.client = Client()
        self.todo = Todo.objects.create(title='Update Test', description='Original desc')
        self.update_url = reverse('todo_update', kwargs={'pk': self.todo.pk})
        self.valid_data = {
            'title': 'Updated Title',
            'description': 'Updated description',
            'completed': True
        }

    def test_update_view_get_returns_200(self):
        """Test GET /todos/<id>/edit/ returns 200."""
        response = self.client.get(self.update_url)
        self.assertEqual(response.status_code, 200)

    def test_update_view_uses_correct_template(self):
        """Test update view uses todo_form.html template."""
        response = self.client.get(self.update_url)
        self.assertTemplateUsed(response, 'todos/todo_form.html')

    def test_update_view_shows_todo_in_context(self):
        """Test update view context contains the todo."""
        response = self.client.get(self.update_url)
        self.assertIn('todo', response.context)
        self.assertEqual(response.context['todo'].pk, self.todo.pk)

    def test_update_view_post_valid_data_redirects_302(self):
        """Test POST with valid data returns 302 redirect."""
        response = self.client.post(self.update_url, self.valid_data)
        self.assertEqual(response.status_code, 302)

    def test_update_view_post_valid_data_redirects_to_detail(self):
        """Test POST redirects to todo_detail."""
        response = self.client.post(self.update_url, self.valid_data, follow=False)
        expected_url = reverse('todo_detail', kwargs={'pk': self.todo.pk})
        self.assertRedirects(response, expected_url, fetch_redirect_response=False)

    def test_update_view_post_updates_todo(self):
        """Test POST updates the Todo in database."""
        self.client.post(self.update_url, self.valid_data)
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, 'Updated Title')
        self.assertEqual(self.todo.description, 'Updated description')
        self.assertTrue(self.todo.completed)

    def test_update_view_returns_404_for_nonexistent(self):
        """Test GET /todos/<id>/edit/ returns 404 for non-existent todo."""
        url = reverse('todo_update', kwargs={'pk': 9999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)


class TodoDeleteViewTests(TestCase):
    """Tests for the TodoDeleteView - delete todo."""

    def setUp(self):
        """Set up test data."""
        self.client = Client()
        self.todo = Todo.objects.create(title='Delete Test')
        self.delete_url = reverse('todo_delete', kwargs={'pk': self.todo.pk})

    def test_delete_view_get_returns_200(self):
        """Test GET /todos/<id>/delete/ returns 200 (confirmation page)."""
        response = self.client.get(self.delete_url)
        self.assertEqual(response.status_code, 200)

    def test_delete_view_uses_correct_template(self):
        """Test delete view uses todo_confirm_delete.html template."""
        response = self.client.get(self.delete_url)
        self.assertTemplateUsed(response, 'todos/todo_confirm_delete.html')

    def test_delete_view_shows_todo_in_context(self):
        """Test delete view context contains the todo."""
        response = self.client.get(self.delete_url)
        self.assertIn('todo', response.context)
        self.assertEqual(response.context['todo'].pk, self.todo.pk)

    def test_delete_view_post_redirects_302(self):
        """Test POST returns 302 redirect after deletion."""
        response = self.client.post(self.delete_url)
        self.assertEqual(response.status_code, 302)

    def test_delete_view_post_redirects_to_list(self):
        """Test POST redirects to todo_list after deletion."""
        response = self.client.post(self.delete_url, follow=False)
        self.assertRedirects(response, reverse('todo_list'), fetch_redirect_response=False)

    def test_delete_view_post_deletes_todo(self):
        """Test POST deletes the Todo from database."""
        initial_count = Todo.objects.count()
        self.client.post(self.delete_url)
        self.assertEqual(Todo.objects.count(), initial_count - 1)
        with self.assertRaises(Todo.DoesNotExist):
            Todo.objects.get(pk=self.todo.pk)

    def test_delete_view_returns_404_for_nonexistent(self):
        """Test GET /todos/<id>/delete/ returns 404 for non-existent todo."""
        url = reverse('todo_delete', kwargs={'pk': 9999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)


class RootRedirectTests(TestCase):
    """Tests for the root URL redirect."""

    def setUp(self):
        """Set up test client."""
        self.client = Client()

    def test_root_url_redirects_to_todos(self):
        """Test that / redirects to /todos/."""
        response = self.client.get('/', follow=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], '/todos/')


class EdgeCaseTests(TestCase):
    """Tests for edge cases and error conditions."""

    def setUp(self):
        """Set up test client."""
        self.client = Client()

    def test_create_todo_with_long_title(self):
        """Test creating a todo with title at max length (200 chars)."""
        create_url = reverse('todo_create')
        data = {
            'title': 'x' * 200,
            'description': 'Max length title test',
        }
        response = self.client.post(create_url, data, follow=False)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Todo.objects.filter(title='x' * 200).exists())

    def test_create_todo_with_blank_description(self):
        """Test creating a todo with blank description."""
        create_url = reverse('todo_create')
        data = {
            'title': 'No Description Todo',
            'description': '',
        }
        response = self.client.post(create_url, data, follow=False)
        self.assertEqual(response.status_code, 302)
        todo = Todo.objects.get(title='No Description Todo')
        self.assertEqual(todo.description, '')

    def test_update_completed_status(self):
        """Test toggling the completed status."""
        todo = Todo.objects.create(title='Toggle Me', completed=False)
        update_url = reverse('todo_update', kwargs={'pk': todo.pk})
        
        # Update to completed
        data = {
            'title': 'Toggle Me',
            'description': '',
            'completed': True
        }
        self.client.post(update_url, data)
        todo.refresh_from_db()
        self.assertTrue(todo.completed)
        
        # Update back to not completed
        data['completed'] = False
        self.client.post(update_url, data)
        todo.refresh_from_db()
        self.assertFalse(todo.completed)

    def test_delete_already_deleted_todo(self):
        """Test deleting a todo that was already deleted (edge case)."""
        todo = Todo.objects.create(title='Double Delete')
        delete_url = reverse('todo_delete', kwargs={'pk': todo.pk})
        
        # First delete
        self.client.post(delete_url)
        
        # Second delete attempt should return 404
        response = self.client.post(delete_url)
        self.assertEqual(response.status_code, 404)
