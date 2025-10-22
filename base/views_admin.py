from django.shortcuts import render, redirect, HttpResponse
from .models import User, Car, Order, Service
from .forms import  AccessOrderForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_protect
from django.db.models import Q
from datetime import date
from django.contrib import messages

#!---------ADMIN------------

# ! ------ admin auth ----------
@csrf_protect
def admin_login(request):
    page = 'login'

    if request.user.is_authenticated :
        return redirect('home')

    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        user = authenticate(request, name=name, password=password)

        if user and user.is_staff :
            login(request, user)
            messages.success(request, f'welcom admin, {user.name}!!')
            return redirect('admin')
        else:
            messages.error(request, 'Invalid username or password')
    
    context = {'page':page}
    return render(request, 'base/login_register.html', context)

@csrf_protect
def admin_logout(request):
    logout(request)
    return render(request, 'base/login_register.html')


# !-------- admin main ---------
#TODO: create a decorator
def admin_required(view_func):
    @login_required
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, 'admin access required!!')
            return redirect('admin_login')
        return view_func(request, *args, **kwargs)
    return _wrapped_view

@admin_required
def admin(request):
    #! -------- middle ---------
    # we use q because we search for FK 
    q = request.GET.get('q', '')
    q_filter = Q()
    if q:
        q_filter |= (
            Q(service__service__icontains=q)|
            Q(user__name__icontains=q)
            )

    # date_filter = request.GET.get('date_filter') if request.GET.get('date_filter') else '' #! we do not need to do that
    date_filter = request.GET.get('date_filter', '')
    status_filter = request.GET.get('status_filter', '')
    
    # Apply date filtering if provided
    filters = {}
    if date_filter:
        filters['due_date'] = date_filter
    
    # Apply status filtering if provided
    if status_filter:
        filters['status'] = status_filter


    # TODO: filter orders by q_filter and dynamic dictionary, q_filter should but beginn
    orders = Order.objects.filter(q_filter, **filters)

    # Apply sorting if requested
    sort_by = request.GET.get('sort_by', '')
    sort_dir = request.GET.get('sort_dir', '')
    if sort_by:
        valid_sort_fields = ['due_date','-due_date', 'status', '-status', 'user__name', '-user__name']
        if sort_by in valid_sort_fields and sort_dir == 'desc':
            orders = orders.order_by(f"-{sort_by}")
        else:
            orders = orders.order_by(sort_by)

    #! --------- LEFT -----------
    #TODO: for today order section
    # all orders to filter them for today orders side bar #! if it not exists the side bar will be empty when filtering the main orders section
    today = date.today()
    today_orders = Order.objects.filter(due_date=today)
    
    #! --------- RIGHT ----------
    
    services = Service.objects.all()
    context = {'orders':orders, 'services':services, 'today':today, 'today_orders':today_orders, 'current_sort': sort_by}
    return render(request, 'base/admin.html', context)



@admin_required
def addService(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        Service.objects.create(service=name)
        return redirect('admin')
    return render(request, 'base/add-service.html')


@admin_required
def admin_edit_order(request, pk):
    #! use get not filter
    order = Order.objects.get(id=pk)
    # to view the details for the determine order
    form = AccessOrderForm(instance=order)
    if request.method == 'POST':
        form = AccessOrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('admin')
    context = {'form':form, 'order':order}
    return render(request, 'base/access-order.html', context)


@admin_required
def deleteOrder(request, pk):
    order = Order.objects.filter(id=pk)
    if request.method == 'POST':
        order.delete()
        return redirect('admin')
    return render(request, 'base/delete.html')