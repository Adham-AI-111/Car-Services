from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CreateOrder
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
# --- for reset password ---
from django.contrib.auth.views import (
    PasswordResetView,
    PasswordResetDoneView,
    PasswordResetConfirmView,
    PasswordResetCompleteView
)
from django.contrib.auth.forms import SetPasswordForm
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from .services.email_services import EmailServices
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes


def home(request):
    return render(request, 'base/home.html')


# !===============USER OPERATIONS===================
# 1 --- add order ---
@login_required(login_url='user-login')
def addOrder(request):
    user = request.user
    if request.method == 'POST':
        # pass args and kwargs
        form = CreateOrder(request.POST , user=user)
        if form.is_valid():
            try:
                order = form.save(commit=False)
                order.user = request.user
                order.save()
                messages.success(request, f'Service order created successfully!')
                return redirect('profile')
            except ValidationError as e:
                if hasattr(e, 'error_dict'):
                    for field , errors in e.error_dict.items():
                        for error in errors:
                            form.add_error(field, error)
                else:
                    # Single error or non-field error, error not from the clean() 
                    messages.error(request, 'Please correct the errors below.')
    else:
        form = CreateOrder(user=user)
    return render(request, 'base/add-order.html', {'form':form})


#! 2 --- reset password ---
# TODO: how is the varible called in classes and how it export from it (email context e.g.)
class CoustomPasswordResetView(PasswordResetView, SuccessMessageMixin):
    template_name = 'base/reset_password/reset_password_form.html'
    success_url = reverse_lazy('confirm-view')
    success_message = 'check your email to reset password link'
    email_template_name = 'base/emails/reset_password_email.html'
    # subject_template_name = 'base/emails/reset_password_email.txt'
    html_email_template_name = 'base/emails/reset_password_email.html'

    def form_valid(self, form):
        # ? another way to send reset password email by your own class
        email = form.cleaned_data['email']
        # # Django's built-in method that finds active users with this email, Returns a list (usually one user, but could be multiple)
        users = form.get_users(email)

        for user in users:
            # Create context for your service
            context = {
                'user': user,
                'domain': self.request.get_host(),
                'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                'token': default_token_generator.make_token(user),
                'protocol': 'https' if self.request.is_secure() else 'http',
            }
            
        #     # Use your existing email service
            email_service = EmailServices()
            email_service.send_password_reset_email(user.email, context)
        return super().form_valid(form)


class CoustomPasswordResetDoneView(PasswordResetDoneView):
    # we will merge the confirm-password temp in email message
    template_name = 'base/reset_password/reset_password_done.html'

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)

class CoustomPasswordResetConfirmView(PasswordResetConfirmView, SuccessMessageMixin): 
    template_name = 'base/reset_password/reset_password_confirm.html'
    success_url = reverse_lazy('complete-view')
    success_message = 'password reset successfully'
    form_class = SetPasswordForm

    def form_valid(self, form):
        return super().form_valid(form)

class CoustomPasswordResetCompleteView(PasswordResetCompleteView):
    template_name = 'base/reset_password/reset_password_complete.html'

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)