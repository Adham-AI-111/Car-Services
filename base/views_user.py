from django.shortcuts import render, redirect
from .models import Car, Order
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .forms import UpdateProfileForm, AddCarForm, SimpleAccessOrderForm
from django.contrib import messages
from datetime import timedelta
from django.utils import timezone
# !---------NORMAL USER------

@login_required(login_url='user-login')
def profile(request):
    q = request.GET.get('q') if request.GET.get('q') != None else ''
    # ! i will not use dynamic pk to make profile page private for its owner, not public
    user = request.user
    # Wrong way --> user_orders = user.set_order.all() #! because order is the container model in this case
    orders = Order.objects.filter(
        Q(due_date__icontains=q),
        user=user
        )
    
    context = {'user':user, 'orders':orders}
    return render(request, 'base/profile.html', context)


@login_required
def cars(request):
    user = request.user
    user_car = user.car_set.all()
    context = {'cars':user_car}
    return render(request, 'base/cars.html', context)


@login_required(login_url='user-login')
def edit_profile(request):
    profile = request.user
    # profile = User.objects.get(user=user)  #!--> we have not use get 
    # by instance we tell django that all changes, will apply on this user profile, do not take new data and stoore it but change the old to new
    form = UpdateProfileForm(instance=profile)
    if request.method == 'POST':
        form = UpdateProfileForm(request.POST, instance=profile)
        form.save()
        return redirect('profile')

    context = {'form':form}
    return render(request, 'base/edit-profile.html', context)


@login_required(login_url='user-login')
def AddCar(request):
    form = AddCarForm()
    if request.method == 'POST':
        form = AddCarForm(request.POST, request.FILES)
        if form.is_valid():
            new_car = form.save(commit=False)
            new_car.user = request.user
            new_car.save()
            messages.success(request, 'car was added successfuly!')
            return redirect('profile')
        
        # brand = request.POST.get('brand')
        # model = request.POST.get('model')
        # plate_number = request.POST.get('plate_number')
        # year = request.POST.get('year')
        # image = request.POST.get('image')
        # car = Car(
        #     user = request.user,
        #     brand=brand,
        #     model=model,
        #     plate_number=plate_number,
        #     year=year,
        #     image=image 
        # )
        # car.save()
        # we have not pass PK because we use not dynamic url
    context = {'form':form}
    return render(request, 'base/add-car.html', context) 


@login_required
def DeleteCar(request, pk):
    # while you does not use a dynamic url you should determine the id and the user to get a correct car 
    car = Car.objects.filter(id=pk, user=request.user)
    if request.method == 'POST':
        car.delete()
        messages.success(request, 'car was deleted!!')
        return redirect('profile')
    return render(request, 'base/delete.html')


@login_required
def EditCar(request, pk):
    # while you does not use a dynamic url you should determine the id and the user to get a correct car
    car = Car.objects.get(id=pk, user=request.user)
    form = AddCarForm(instance=car)
    if request.method=='POST':
        form = AddCarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, 'Car updated successfully!')
            return redirect('cars')
    context = {'form':form, 'car': car}
    return render(request, 'base/edit-car.html', context)

@login_required(login_url='user-login')
def user_edit_order(request, pk):
    page = 'user-access'
    order = Order.objects.get(id=pk, user=request.user)
    today = timezone.now() 
    form = SimpleAccessOrderForm(instance=order)

    if today - order.created > timedelta(days=1):
        messages.error(request, 'please contact with support team')
        return redirect('profile')
    
    if request.method == 'POST':
        form = SimpleAccessOrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, 'order was updated!!')
            return redirect('profile')
        else:
            form = SimpleAccessOrderForm(instance=order)

    context = {'order':order, 'today':today, 'form':form, 'page':page}
    return render(request, 'base/access-order.html', context)