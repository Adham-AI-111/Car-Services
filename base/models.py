from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from phonenumber_field.modelfields import PhoneNumberField
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.contrib import messages
from datetime import datetime, date


STATUS_CHOICES= [
    ('pending', 'pending'),
    ('in progress', 'in progress'),
    ('done', 'done'),
    ('cancelled', 'cancelled')
]


class UserManager(BaseUserManager):
    """
    Custom user manager that creates users without requiring a username.
    Uses email as the primary identifier.
    """
    
    def create_user(self, email, password=None, **extra_fields):
        """
        Create and return a regular user with the given email and password.
        """
        if not email:
            raise ValueError('The Email field must be set')
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        """
        Create and return a superuser with the given email and password.
        """
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    name = models.CharField(max_length=100, unique=True, null=True)
    email = models.EmailField(unique=True)
    # ! the password field was found in the main user class 
    phone = PhoneNumberField()

    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']
    username = None


class Car(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    brand = models.CharField(max_length=30)
    model = models.CharField(max_length=30)
    plate_number = models.CharField(max_length=10, unique=True)
    year = models.IntegerField()
    image = models.ImageField(upload_to='car_images/', blank=True, null=True)

    def __str__(self):
        return f'Brand: {self.brand}, Model: {self.model}'


class Service(models.Model):
    service = models.CharField(max_length=60)

    def __str__(self):
        return f'{self.service}'


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    car = models.ForeignKey(Car, on_delete=models.SET_NULL, null=True)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    status = models.CharField(max_length=30, default='pending', choices=STATUS_CHOICES)
    address = models.CharField(max_length=255)
    comment = models.TextField(blank=True)
    due_date = models.DateField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-due_date']


    def __str__(self):
        return f"{self.service} for {self.user} - {self.status}"


    @property
    def time_since_created(self):
        now = timezone.now()               # datetime.datetime
        created_time = self.created        # datetime.datetime
        delta = now - created_time         # datetime - datetime = timedelta
        return round(delta.total_seconds() / 3600, 2)


    def clean(self):
        # to apply all validation that found in clean()
        cleaned_data =  super().clean()

        # prevent order on past date
        if self.due_date and self.due_date < date.today():
            raise ValidationError('you can not book order in the past')
        
        # prevent user from add two orders in one day for one car
        if self.user and self.due_date and self.car:
            existing_orders = Order.objects.filter(user=self.user, due_date=self.due_date, car=self.car).exclude(pk=self.pk) #exclude to exclude the order from the list when update it
            if existing_orders.exists():
                raise ValidationError('you cannot book two orders in one day please contact with the managment!')
        return cleaned_data


    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

