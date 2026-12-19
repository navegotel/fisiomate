import datetime
from django.utils.translation import gettext as _
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from ..models import ToDo
from ..menu import MAIN_MENU_ITEMS

@login_required
def view_todos(request, year=None, month=None):
    today = datetime.date.today()
    if year is None:
        year = today.year
    if month is None:
        month = today.month
    months = ToDo.objects.dates('due_date', 'month')
    context = {
        'main_menu_items': MAIN_MENU_ITEMS,
        'title': "ToDos",
        'months': months,
        'selected_year': year,
        'selected_month': month,
    }
    print(context)
    return render(request, 'fisiocore/todo/view_todos.html', context)

@login_required
def add_todo(request):
    pass
    

@login_required
def edit_todo(request, todo_id):
    pass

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
    
