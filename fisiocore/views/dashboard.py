
import datetime
from django.http import HttpResponse
from django.db.models import Count, Q
from django.db.models.functions import TruncMonth, TruncYear
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.translation import gettext as _
from ..models import Patient, Session, ToDo
from ..menu import MAIN_MENU_ITEMS




@login_required
def dashboard(request):
    today = datetime.date.today()
    weekstart = datetime.date.today()
    weekstart -= datetime.timedelta(days=weekstart.weekday())
    weekend = weekstart + datetime.timedelta(days=7)
    try:
        appointmentscope = request.GET['appointmentscope']
    except KeyError:
        appointmentscope = 'day'
    if appointmentscope == 'day':
        sessions = Session.objects.filter(date=today)
    elif appointmentscope == 'week':
        sessions = Session.objects.filter(
            date__gte=weekstart,
            date__lt=weekend
        )
    elif appointmentscope == 'month':
        sessions = Session.objects.filter(date__month=today.month, date__year=today.year)
    
    try:
        todoscope = request.GET['todoscope']
    except KeyError:
        todoscope = 'day'
    if todoscope == 'day':
        todos = ToDo.objects.filter(Q(due_date__lt=today, done=False)|Q(due_date__gte=today))
    elif todoscope == 'week':
        todos = ToDo.objects.filter(Q(due_date__gte=weekstart, due_date__lt=weekend)|Q(due_date__lt=today, done=False))
    elif todoscope == 'month':
        todos = ToDo.objects.filter(Q(due_date__month=today.month, due_date__year=today.year)| Q(due_date__lt=today, done=False))
        
    context = {
        'title': _("Dashboard"),
        'main_menu_items': MAIN_MENU_ITEMS,
        'sessions': sessions,
        'appointmentscope': appointmentscope,
        'todoscope': todoscope,
        'todos': todos
    }
    return render(request, 'fisiocore/dashboard/dashboard.html', context)
@login_required
def stats(request):
    p = {}
    p['total'] = Patient.objects.count()
    p['in_treatment'] = Patient.objects.filter(in_treatment=True).count()
    s = {}
    s['year'] = Session.objects.annotate(year = TruncYear("date")).values('year').annotate(count=Count("id"))
    print(s['year'])
    s['month'] = Session.objects.annotate(month = TruncMonth("date")).values('month').annotate(count=Count("id"))
    context = {
        'title': _("Statistics"),
        'main_menu_items': MAIN_MENU_ITEMS,
        'patients' : p,
        'sessions': s
    }
    return render(request, 'fisiocore/view_stats.html', context)


@login_required
def userprofile(request):
    context = {
        'title': _("User Profile"),
        'main_menu_items': MAIN_MENU_ITEMS,
        'user': request.user,
    }
    return render(request, 'fisiocore/userprofile.html', context)
