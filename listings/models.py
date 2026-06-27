from django.db import models
from django.conf import settings

class Listing(models.Model):   #landlord ko lagi 
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    landlord = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='listings')
    title = models.CharField(max_length=255)
    description = models.TextField()
    property_type = models.CharField(max_length=50)  # Single Room, Flat, Apartment, House, etc.
    province = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    city = models.CharField(max_length=100, blank=True, null=True)
    monthly_rent = models.PositiveIntegerField()  # NPR
    security_deposit = models.PositiveIntegerField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='listings/', blank=True, null=True)

    def __str__(self):
        return self.title
