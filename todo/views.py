from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm


def task_list(request):
    tasks = Task.objects.all().order_by('-created_date')

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    uncompleted_tasks = total_tasks - completed_tasks

    context = {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'uncompleted_tasks': uncompleted_tasks,
    }
    return render(request, 'todo/task_list.html', context)


def task_create(request):
    print("Метод запроса:", request.method)  # ОТЛАДКА

    if request.method == 'POST':
        print("POST данные:", request.POST)  # ОТЛАДКА - посмотрим, что приходит
        form = TaskForm(request.POST)
        print("Форма создана, валидна?", form.is_valid())  # ОТЛАДКА
        print("Ошибки формы:", form.errors)  # ОТЛАДКА - если есть ошибки, увидим

        if form.is_valid():
            task = form.save()
            print("Задача сохранена! ID:", task.id)  # ОТЛАДКА
            return redirect('task_list')
        else:
            print("Форма невалидна!")  # ОТЛАДКА
    else:
        form = TaskForm()
        print("GET запрос - показываем пустую форму")  # ОТЛАДКА

    return render(request, 'todo/task_form.html', {'form': form, 'action': 'Создать'})

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
        else:
            form = TaskForm(instance=task)

        return render(request, 'todo/task_form.html', {'form': form, 'action': 'Изменить'})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(request, 'todo/task_confirm_delete.html', {'task': task})


def task_toggle(request, pk):
    """Переключение статуса задачи (выполнено/не выполнено)"""
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

