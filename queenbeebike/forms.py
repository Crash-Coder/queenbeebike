from django import forms
from .models import Customer, Inventory, Appointment

class EditCustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone_number', 'address']

class AddCustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone_number', 'address']

class InventoryForm(forms.ModelForm):
    class Meta:
        model = Inventory
        fields = [
            'part_number', 'part_name', 'quantity', 
            'cost', 'location', 
            'description', 'supplier'
        ]
        widgets = {
            'part_number': forms.TextInput(attrs={'class': 'table-input', 'placeholder': 'Part Number'}),
            'part_name': forms.TextInput(attrs={'class': 'table-input', 'placeholder': 'Part Name'}),
            'quantity': forms.NumberInput(attrs={'class': 'table-input', 'min': '0' ,'placeholder': 'Quantity'}),
            'cost': forms.NumberInput(attrs={'class': 'table-input', 'placeholder': 'Cost'}),
            'location': forms.Select(attrs={'class': 'table-input', 'placeholder': 'Location'}),
            'description': forms.TextInput(attrs={'class': 'table-input', 'placeholder': 'Description'}),
            'supplier': forms.TextInput(attrs={'class': 'table-input', 'placeholder': 'Supplier'}),
        }

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['customer', 'date', 'service_details', 'parts', 'technician']

        widgets = {
            'customer': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'service_details': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'parts': forms.SelectMultiple(attrs={'class': 'form-control'}),
            'technician': forms.Select(attrs={'class': 'form-control'}),
        }