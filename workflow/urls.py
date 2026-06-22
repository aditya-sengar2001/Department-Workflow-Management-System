from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path(
        'complete/<int:task_id>/',
        views.complete_task,
        name='complete_task'
    ),
    path(
    'create-task/',
    views.create_task,
    name='create_task'
    ),
    path(
    'reminder/<int:task_id>/',
    views.send_reminder,
    name='send_reminder'
    ),
    path(
    'delete/<int:task_id>/',
    views.delete_task,
    name='delete_task'
),
]