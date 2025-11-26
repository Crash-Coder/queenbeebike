from django.urls import path
from . views import home, customers_list, add_customer, edit_customer, delete_customer, inventory_list_and_add, delete_inventory, edit_inventory, appointments_list, create_appointment, delete_appointment, edit_appointment, search_customer


urlpatterns = [
    path('', home, name='home'),
    path('customers/', customers_list, name='customers'),
    path('customers/add/', add_customer, name='add_customer'),
    path('customers/edit/<int:customer_id>/', edit_customer, name='edit_customer'),
    path('customers/delete/<int:customer_id>/', delete_customer, name='delete_customer'),
    path('inventory/', inventory_list_and_add, name='inventory'),
    path('inventory/add/', inventory_list_and_add, name='add_inventory_item'),
    path('inventory/delete/<int:item_id>/', delete_inventory, name='delete_inventory_item'),
    path('inventory/edit/<int:item_id>/', edit_inventory, name='edit_inventory_item'),
    path('appointments/', appointments_list, name='appointments'),
    path('appointments/add/', create_appointment, name='add_appointment'),
    path('appointments/delete/<int:appointment_id>/', delete_appointment, name='delete_appointment'),
    path('appointments/edit/<int:appointment_id>/', edit_appointment, name='edit_appointment'),
    path('customers/display', search_customer, name='search_customer')
]