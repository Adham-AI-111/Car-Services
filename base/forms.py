from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from .models import User, Order, Car
from django import forms
from .mixins import UserFilteredQuerysetMixin

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['email', 'name', 'phone', 'password1', 'password2']

    # this function is used to remove the username field and add proper fields, without it the user will not be able to signup
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remove the username field that UserCreationForm automatically adds
        if 'username' in self.fields:
            del self.fields['username']
        # Ensure fields are properly labeled
        self.fields['email'].label = 'Email'
        self.fields['name'].label = 'Name'
        self.fields['phone'].label = 'Phone Number'
        self.fields['name'].help_text = ''
        self.fields['email'].help_text = ''
        self.fields['phone'].help_text = ''


class CreateOrder(ModelForm):
    class Meta:
        model = Order
        fields = ['car', 'service', 'address', 'status', 'due_date', 'comment']
        # exclude = ['user', 'created', 'status']
        # define and determine the data field into data type
        widgets = {
            'due_date': forms.DateInput(attrs={'type':'date'})
        }

    # filter the cars based on those own user
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        # print("USER:", user)
        super().__init__(*args, **kwargs)
        if user:
            self.fields['car'].queryset = Car.objects.filter(user=user)




class UpdateProfileForm(ModelForm):
    class Meta:
        model = User
        fields = ['name', 'email', 'phone']

        widgets = {
            'email': forms.DateInput(attrs={'type':'email'})
        }


class AccessOrderForm(ModelForm):
    class Meta:
        model = Order
        fields = '__all__'
        exclude = ['user', 'created']
        widgets = {
            'due_date': forms.DateInput(attrs={'type':'date'}),
        }

class SimpleAccessOrderForm(ModelForm, UserFilteredQuerysetMixin):
    user_filtered_fields = {'car': 'user'}

    class Meta:
        model = Order
        fields = '__all__'
        exclude = ['user', 'created', 'status']
        widgets = {
            'due_date': forms.DateInput(attrs={'type':'date'}),
        }

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user  # Pass the current user
        return kwargs



class AddCarForm(ModelForm):
    class Meta:
        model = Car
        fields = ['brand', 'model', 'plate_number', 'year', 'image']
        widgets = {
            'brand': forms.TextInput(attrs={
                'placeholder' : 'e.g. Toyota'
            }),
            'model': forms.TextInput(attrs={
                'placeholder': 'e.g. Crolla'
            }),
            'image': forms.FileInput(attrs={
                'accept': 'image/*'
            }),
        }
