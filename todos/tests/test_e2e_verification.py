"""
End-to-End Verification Tests for Django Todo Application.

This module performs comprehensive verification:
- Migrations execute without errors
- Development server starts successfully (via Django checks)
- Root URL redirects to /todos/
- /todos/ returns HTML containing 'todo' (case insensitive)
- /todos/new/ returns form HTML
- CSRF token present in forms
"""
import sys
from io import StringIO
from django.test import TestCase, Client
from django.urls import reverse
from django.core.management import call_command


class EndToEndVerificationTests(TestCase):
    """End-to-End Verification test suite."""

    @classmethod
    def setUpClass(cls):
        """Set up class-level test fixtures."""
        super().setUpClass()
        cls.client = Client()

    def test_01_migrations_execute_without_errors(self):
        """[TASK-07] Migrations execute without errors.

        Verifies that all Django migrations can be applied cleanly.
        """
        out = StringIO()
        err = StringIO()
        try:
            call_command('migrate', '--run-syncdb', stdout=out, stderr=err)
            self.assertNotIn('error', out.getvalue().lower())
            self.assertNotIn('traceback', err.getvalue().lower())
        except Exception as e:
            self.fail(f"Migrations failed with error: {e}")

    def test_02_development_server_check_passes(self):
        """[TASK-07] Development server starts successfully.

        Verifies that Django's system checks pass with no critical errors.
        """
        out = StringIO()
        call_command('check', stdout=out)
        output = out.getvalue()
        self.assertIn('System check identified no issues', output)

    def test_03_root_url_redirects_to_todos(self):
        """[TASK-07] Root URL redirects to /todos/.

        Verifies that GET / returns a 302 redirect to /todos/.
        """
        response = self.client.get('/', follow=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], '/todos/')

    def test_04_todos_list_returns_html_with_todo_text(self):
        """[TASK-07] /todos/ returns HTML containing 'todo' (case insensitive).

        Verifies that the todos list page returns HTML with todo-related content.
        """
        response = self.client.get('/todos/')
        self.assertEqual(response.status_code, 200)
        content = response.content.decode('utf-8').lower()
        self.assertIn('todo', content)

    def test_05_todos_new_returns_form_html(self):
        """[TASK-07] /todos/new/ returns form HTML.

        Verifies that the new todo page contains a form element.
        """
        response = self.client.get('/todos/new/')
        self.assertEqual(response.status_code, 200)
        content = response.content.decode('utf-8')
        # Form check - look for <form tag (case insensitive)
        self.assertRegex(content, r'<form', msg="Form element not found in response")

    def test_06_csrf_token_present_in_forms(self):
        """[TASK-07] CSRF token present in forms.

        Verifies that Django CSRF middleware token is present in forms.
        """
        response = self.client.get('/todos/new/')
        self.assertEqual(response.status_code, 200)
        content = response.content.decode('utf-8')
        self.assertIn('csrfmiddlewaretoken', content)

    def test_e2e_complete_flow(self):
        """[TASK-07] Complete E2E verification flow.

        Runs through the entire verification checklist in sequence.
        """
        from todos.models import Todo

        # Create a test todo to verify full functionality
        todo_count_before = Todo.objects.count()

        # 1. Verify root redirect
        response = self.client.get('/', follow=False)
        self.assertEqual(response.status_code, 302)

        # 2. Verify todos list has 'todo' text
        response = self.client.get('/todos/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('todo', response.content.decode().lower())

        # 3. Verify new todo form has CSRF
        response = self.client.get('/todos/new/')
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        self.assertIn('csrfmiddlewaretoken', content)
        self.assertIn('<form', content)

        # 4. Create a todo via form POST
        response = self.client.post('/todos/new/', {
            'title': 'E2E Test Todo',
            'description': 'Created during E2E verification',
            'completed': False
        }, follow=False)
        self.assertEqual(response.status_code, 302)

        todo_count_after = Todo.objects.count()
        self.assertEqual(todo_count_after, todo_count_before + 1)

        # Verify the todo was created
        todo = Todo.objects.get(title='E2E Test Todo')
        self.assertEqual(todo.description, 'Created during E2E verification')
        self.assertFalse(todo.completed)
