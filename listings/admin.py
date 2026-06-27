from django.contrib import admin
from .models import Listing

@admin.register(Listing)    #for us admin to manage the listings 
class ListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'landlord', 'monthly_rent', 'status', 'created_at')
    list_filter = ('status', 'province', 'district')
    search_fields = ('title', 'description', 'city')
