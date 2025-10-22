from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import SignupForm
from .models import User
from .services.email_services import EmailServices
# ! ============REGISTERATION===============
def loginUser(request):
    page = 'login'
    
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        email = request.POST.get('email')  
        password = request.POST.get('password')
        # check if user email is found
        try:
            user = User.objects.get(email=email)
        except:
            print('email was not found!!')

        # check if user exists
        user = authenticate(request, email=email, password=password)
        if user is not None:
            login(request, user)
            
            # ! for email
            user_name = user.name
            user_email = user.email
            email_srvice = EmailServices()
            # ? the email body was in the template
            if email_srvice.send_welcome_email(user_email, user_name):
                messages.success(request, 'Registration successful! Check your email.')
            else:
                messages.error(request, 'Registration successful, but welcome email failed.')

            return redirect('home')
        else:
            messages.error(request, 'email or password was wrong!!')
    

    context = {'page':page}
    return render(request, 'base/login_register.html', context)


def signup(request):
    form = SignupForm()
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            # delay save user untill edit his name
            new_user = form.save(commit=False)
            new_user.name = new_user.name.lower()
            new_user.save()
            login(request, new_user)
            messages.success(request, f'Account created successfully! Welcome, {new_user.name}!')
            return redirect('home')
        else:
            messages.info(request, 'Please correct the errors below.')

    context = {'form':form}
    return render(request, 'base/login_register.html', context)


@login_required(login_url='loginUser')
def logoutUser(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return render(request, 'base/home.html')
