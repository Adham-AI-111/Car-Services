from django.contrib import admin
from .models import User, Service, Order, Car

# Register your models here.
admin.site.register(User)
admin.site.register(Service)
admin.site.register(Order)
admin.site.register(Car)