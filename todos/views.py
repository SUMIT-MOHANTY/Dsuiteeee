"""
Django views for Todo CRUD operations.

This module provides class-based views for listing, creating, reading,
updating, and deleting Todo items using Django's generic CBVs.
"""
from django.shortcuts import get_object_or_404, redirect
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy
from .models import Todo


class TodoListView(ListView):
    """
    ListView to display all todo items.
    
    URL: /todos/
    Template: todos/todo_list.html
    Context: todo_list (all Todo objects ordered by -created_at)
    """
    model = Todo
    template_name = 'todos/todo_list.html'
    context_object_name = 'todo_list'
    queryset = Todo.objects.all().order_by('-created_at')


class TodoDetailView(DetailView):
    """
    DetailView to display a single todo item.
    
    URL: /todos/<id>/
    Template: todos/todo_detail.html
    Context: todo (the Todo object)
    """
    model = Todo
    template_name = 'todos/todo_detail.html'
    context_object_name = 'todo'


class TodoCreateView(CreateView):
    """
    CreateView to create a new todo item.
    
    URL: /todos/new/ (GET shows form, POST creates)
    Template: todos/todo_form.html
    Fields: title, description, completed
    Success URL: /todos/
    """
    model = Todo
    template_name = 'todos/todo_form.html'
    fields = ['title', 'description', 'completed']
    success_url = reverse_lazy('todo_list')

    def form_valid(self, form):
        """Process valid form data and redirect to todo list."""
        return super().form_valid(form)


class TodoUpdateView(UpdateView):
    """
    UpdateView to edit an existing todo item.
    
    URL: /todos/<id>/edit/ (GET shows form, POST updates)
    Template: todos/todo_form.html
    Fields: title, description, completed
    Success URL: /todos/<id>/
    """
    model = Todo
    template_name = 'todos/todo_form.html'
    fields = ['title', 'description', 'completed']

    def get_success_url(self):
        """Redirect to the detail view of the updated todo."""
        return reverse_lazy('todo_detail', kwargs={'pk': self.object.pk})


class TodoDeleteView(DeleteView):
    """
    DeleteView to delete a todo item.
    
    URL: /todos/<id>/delete/ (POST)
    Success URL: /todos/
    """
    model = Todo
    template_name = 'todos/todo_confirm_delete.html'
    success_url = reverse_lazy('todo_list')
    context_object_name = 'todo'
