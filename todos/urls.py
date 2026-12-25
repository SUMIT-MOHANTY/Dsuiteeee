"""
URL configuration for the todos app.

Routes:
    - /           -> TodoListView (list all todos)
    - <id>/       -> TodoDetailView (view single todo)
    - new/        -> TodoCreateView (create new todo)
    - <id>/edit/  -> TodoUpdateView (edit todo)
    - <id>/delete/ -> TodoDeleteView (delete todo)
"""
from django.urls import path
from . import views


# URL patterns for todo CRUD operations
urlpatterns = [
    # List all todos
    path('', views.TodoListView.as_view(), name='todo_list'),
    
    # Create new todo
    path('new/', views.TodoCreateView.as_view(), name='todo_create'),
    
    # View single todo
    path('<int:pk>/', views.TodoDetailView.as_view(), name='todo_detail'),
    
    # Edit existing todo
    path('<int:pk>/edit/', views.TodoUpdateView.as_view(), name='todo_update'),
    
    # Delete todo
    path('<int:pk>/delete/', views.TodoDeleteView.as_view(), name='todo_delete'),
]
