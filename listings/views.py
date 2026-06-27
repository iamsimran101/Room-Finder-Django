from django.shortcuts import render, redirect 
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Listing
from .forms import ListingForm
from .filters import ListingFilterForm


# def homepage(request): 1st homepage looked like this 
#     listings = Listing.objects.filter(status='approved').order_by('-created_at') #fetching approved listings from the admin side as we add details to our landlord's information 
#     return render(request, 'listings/homepage.html', {'listings': listings})

def homepage(request): #2nd home page function after adding the search & filters form 
    form = ListingFilterForm(request.GET)
    listings = Listing.objects.filter(status='approved').order_by('-created_at')

    if form.is_valid():
        data = form.cleaned_data
        if data.get('province'):
            listings = listings.filter(province=data['province'])
        if data.get('district'):
            listings = listings.filter(district__icontains=data['district'])
        if data.get('min_price'):
            listings = listings.filter(monthly_rent__gte=data['min_price'])
        if data.get('max_price'):
            listings = listings.filter(monthly_rent__lte=data['max_price'])
        if data.get('keyword'):
            listings = listings.filter(title__icontains=data['keyword']) | listings.filter(description__icontains=data['keyword'])

    return render(request, 'listings/homepage.html', {'listings': listings, 'form': form})


@login_required
def landlord_dashboard(request):
    return render(request, 'listings/landlord_dashboard.html')

@login_required
def admin_dashboard(request):
    return render(request, 'listings/admin_dashboard.html')

@login_required
def add_listing(request):
    # Security Check: Only landlords can access this page
    if request.user.role != 'landlord':
        messages.error(request, "You are not authorized to add a listing.")
        return redirect('homepage')

    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            # Save the form data but don't commit to database yet (we need to add landlord and status first)
            listing = form.save(commit=False)
            listing.landlord = request.user  # Assign the logged-in user as the owner
            listing.status = 'pending'       # Set status to pending (waiting for admin)
            listing.save()                   # Now save to database
            messages.success(request, "Listing submitted successfully! Waiting for admin approval.")
            return redirect('landlord_dashboard')  # Send back to dashboard
    else:
        form = ListingForm()

    return render(request, 'listings/add_listing.html', {'form': form})

@login_required
def pending_listings(request):
    #Only admin can access this
    if request.user.role != 'admin':
        messages.error(request, "You are not authorized to access this page.")
        return redirect('homepage')

    # Get all listings with status = 'pending'
    pending_listings = Listing.objects.filter(status='pending').order_by('-created_at')
    return render(request, 'listings/pending_listings.html', {'pending_listings': pending_listings})

@login_required
def approve_listing(request, listing_id):
    #Only admin can approve
    if request.user.role != 'admin':
        messages.error(request, "You are not authorized to perform this action.")
        return redirect('homepage')

    try:
        listing = Listing.objects.get(id=listing_id, status='pending')
        listing.status = 'approved'
        listing.save()
        messages.success(request, f"Listing '{listing.title}' has been approved and is now visible to tenants.")
    except Listing.DoesNotExist:
        messages.error(request, "Listing not found or already processed.")

    return redirect('pending_listings')

@login_required
def reject_listing(request, listing_id):
    # Only admin can reject
    if request.user.role != 'admin':
        messages.error(request, "You are not authorized to perform this action.")
        return redirect('homepage')

    try:
        listing = Listing.objects.get(id=listing_id, status='pending')
        listing.status = 'rejected'
        listing.save()
        messages.success(request, f"Listing '{listing.title}' has been rejected.")
    except Listing.DoesNotExist:
        messages.error(request, "Listing not found or already processed.")

    return redirect('pending_listings')


def listing_detail(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    
    #Only show if approved, OR if the logged-in user is the landlord or admin
    if listing.status != 'approved':
        if not request.user.is_authenticated or (request.user != listing.landlord and request.user.role != 'admin'):
            messages.error(request, "This listing is not available.")
            return redirect('homepage')
    
    return render(request, 'listings/listing_detail.html', {
    'listing': listing,
    'landlord_phone': listing.landlord.phone if listing.landlord.phone else 'Not provided',
    })

@login_required
def my_listings(request):
    # Only landlords can access this
    if request.user.role != 'landlord':
        messages.error(request, "You are not authorized to view this page.")
        return redirect('homepage')
    
    listings = Listing.objects.filter(landlord=request.user).order_by('-created_at')
    return render(request, 'listings/my_listings.html', {'listings': listings})

@login_required
def edit_listing(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    
    #Only the landlord who owns it OR admin can edit
    if request.user != listing.landlord and request.user.role != 'admin':
        messages.error(request, "You are not authorized to edit this listing.")
        return redirect('homepage')
    
    if request.method == 'POST':
        form = ListingForm(request.POST, request.FILES, instance=listing)
        if form.is_valid():
            form.save()
            messages.success(request, "Listing updated successfully!")
            return redirect('my_listings')
    else:
        form = ListingForm(instance=listing)
    
    return render(request, 'listings/edit_listing.html', {'form': form, 'listing': listing})

@login_required
def delete_listing(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    
    # Security: Only the landlord who owns it OR admin can delete
    if request.user != listing.landlord and request.user.role != 'admin':
        messages.error(request, "You are not authorized to delete this listing.")
        return redirect('homepage')
    
    if request.method == 'POST':
        listing.delete()
        messages.success(request, "Listing deleted successfully!")
        return redirect('my_listings')
    
    return render(request, 'listings/delete_confirm.html', {'listing': listing})