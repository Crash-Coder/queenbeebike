from django.contrib import admin
from .models import Customer, Inventory

# Register your models here.
admin.site.register(Customer)
admin.site.register(Inventory)
