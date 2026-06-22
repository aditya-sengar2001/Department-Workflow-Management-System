from django.shortcuts import render, redirect, get_object_or_404
from .models import Task, Department
from .forms import TaskForm
from django.db.models import Q

def task_list(request):

    query = request.GET.get('q')

    tasks = Task.objects.all()

    if query:
        tasks = tasks.filter(
            Q(title__icontains=query)
        )

    total_tasks = Task.objects.count()

    pending_tasks = Task.objects.filter(
        status="Pending"
    ).count()

    completed_tasks = Task.objects.filter(
        status="Completed"
    ).count()

    return render(
        request,
        'task_list.html',
        {
            'tasks': tasks,
            'total_tasks': total_tasks,
            'pending_tasks': pending_tasks,
            'completed_tasks': completed_tasks,
        }
    )

def complete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    if task.current_department.name == "Sales":
        task.current_department = Department.objects.get(name="SERVICES")

    elif task.current_department.name == "SERVICES":
        task.current_department = Department.objects.get(name="Accounts")

    elif task.current_department.name == "Accounts":
        task.status = "Completed"

    task.save()

    return redirect('task_list')

def create_task(request):

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm()

    return render(
        request,
        'create_task.html',
        {'form': form}
    )

def send_reminder(request, task_id):

        task = get_object_or_404(Task, id=task_id)

        if task.status != "Completed":
           task.reminder_count += 1
           task.save()

        return redirect('task_list')


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('task_list')