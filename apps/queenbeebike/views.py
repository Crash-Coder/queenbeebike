from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer, Inventory, Appointment
from .forms import AddCustomerForm, EditCustomerForm, InventoryForm, AppointmentForm

# Create your views here.

def home(request):
    return render(request, 'queenbeebike/home.html')

def customers_list(request):
    customer = Customer.objects.all()

    return render(request, 'queenbeebike/customers.html', {'customers': customer})

def search_customer(request, customer):
        
    search = request.GET.get('search')

    if search:
        customer = customer.filter(phone_number__icontains=search)

    return render(request, 'queenbeebike/customer_result.html', {'customers': customer})

def edit_customer(request, customer_id):
    customer = get_object_or_404(Customer, pk=customer_id)

    if request.method == "POST":
        form = EditCustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect("customers")
    else:
        form = EditCustomerForm(instance=customer)
    return render(request, "queenbeebike/edit_customer.html", {"form": form, "customer": customer}) 

def add_customer(request):
    if request.method == "POST":
        form = AddCustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("customers")
    else:
        form = AddCustomerForm()
    return render(request, "queenbeebike/add_customer.html", {"form": form})    

def delete_customer(request, customer_id):
    if request.method == "POST":
        customer = get_object_or_404(Customer, pk=customer_id)
        customer.delete()
        return redirect("customers")
    return render(request, "queenbeebike/delete_customer.html", {"customer_id": customer_id})

def inventory_list_and_add(request):
    # 1. Handle Form Submission (POST Request)
    if request.method == "POST":
        form = InventoryForm(request.POST)
        if form.is_valid():
            form.save()
            # Use the correct URL name for redirection after successful submission
            return redirect("inventory") 
        # If the form is NOT valid, the code proceeds to re-render the page
        # with the form errors and the existing inventory list.
    
    # 2. Handle Page Display (GET Request or Invalid POST)
    else:
        # Create a new, empty form for display
        form = InventoryForm() 
    
    # Fetch the entire inventory list
    inventory = Inventory.objects.all()
    
    # Pass both the inventory list and the form object to the template
    context = {
        'inventory': inventory,
        'form': form,
    }
    
    
    # Assuming your template is now used for both displaying and adding
    return render(request, 'queenbeebike/inventory_list.html', context)

def edit_inventory(request, item_id):
    inventory_item = get_object_or_404(Inventory, pk=item_id)

    if request.method == "POST":
        form = InventoryForm(request.POST, instance=inventory_item)
        if form.is_valid():
            form.save()
            return redirect("inventory")
    else:
        form = InventoryForm(instance=inventory_item)
    return render(request, "queenbeebike/edit_inventory.html", {"form": form, "inventory_item": inventory_item})

def delete_inventory(request, item_id):
    if request.method == "POST":
        inventory_item = get_object_or_404(Inventory, pk=item_id)
        inventory_item.delete()
        return redirect("inventory")
    return render(request, "queenbeebike/delete_inventory.html", {"inventory_id": item_id})    

def create_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("appointments")
    else:
        form = AppointmentForm()
    return render(request, "queenbeebike/create_appointment.html", {"form": form}) 

def appointments_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'queenbeebike/appointments.html', {'appointments': appointments})

def delete_appointment(request, appointment_id):
    if request.method == "POST":
        appointment = get_object_or_404(Appointment, pk=appointment_id)
        appointment.delete()
        return redirect("appointments")
    return render(request, "queenbeebike/delete_appointment.html", {"appointment_id": appointment_id})  

def edit_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, pk=appointment_id)

    if request.method == "POST":
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect("appointments")
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, "queenbeebike/edit_appointment.html", {"form": form, "appointment": appointment})