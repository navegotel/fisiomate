import datetime
from django.utils.translation import gettext as _
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.urls import reverse
from ..models import ToDo
from ..menu import MAIN_MENU_ITEMS
from ..forms import ToDoForm

@login_required
def view_todos(request, year=None, month=None):
    today = datetime.date.today()
    if year is None:
        year = today.year
    if month is None:
        month = today.month
    months = ToDo.objects.dates('due_date', 'month')
    todos = ToDo.objects.filter(due_date__month=month, due_date__year=year)
    context = {
        'main_menu_items': MAIN_MENU_ITEMS,
        'title': "ToDos",
        'months': months,
        'selected_year': year,
        'selected_month': month,
        'todos': todos
    }
    return render(request, 'fisiocore/todo/view_todos.html', context)

@login_required
def add_todo(request):
    context = {
        'main_menu_items': MAIN_MENU_ITEMS,
        'title': "Add ToDo",
        'buttonlabel': _('Add ToDo'),
        'cancelurl': reverse('fisiocore:view_todos'),
    }
    if request.method == "POST":
        form = ToDoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('fisiocore:view_todos'))
        else:
            rendered_form = form.render('fisiocore/todo/todo_form.html')
            context['form'] = rendered_form
            return render(request, 'add.html', context)
    form = ToDoForm(initial={'user':request.user.id})
    rendered_form = form.render('fisiocore/todo/todo_form.html')
    context['form'] = rendered_form
    return render(request, 'add.html', context)

@login_required
def edit_todo(request, todo_id):
    if request.method == "POST":
        todo = ToDo.objects.get(pk=todo_id)

@login_required
def toggle_todo(request):
    _ , id_str = request.POST['todo_name'].split("_")
    todo = ToDo.objects.get(pk=int(id_str))
    if request.POST['checked'] == "true":
        todo.done = True
    elif request.POST['checked'] == "false":
        todo.done = False
    todo.save()
    return HttpResponse("200 Ok")
    
