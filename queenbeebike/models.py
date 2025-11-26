from django.db import models 

# Create your models here.

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.name
    
LOCATION_CHOICES = [
    ('shop', 'Shop'),
    ('mobile1', 'Mobile Van 1'),
    ('mobile2', 'Mobile Van 2'),
]
    
class Inventory(models.Model):
    part_number = models.CharField(max_length=50, unique=True)
    part_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(choices=LOCATION_CHOICES)
    description = models.TextField(blank=True, null=True)
    supplier = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
    # Auto-set price based on cost if price wasn’t manually changed
        if self.cost:
            self.price = self.cost * 2
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.part_name} ({self.part_number})"
    
class Tech(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    
    def __str__(self):
        return self.name

class Appointment(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    date = models.DateTimeField()
    service_details = models.TextField()
    parts = models.ManyToManyField(Inventory, blank=True)
    technician = models.ForeignKey(Tech, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Appointment for {self.customer.name} on {self.date}"
    


