from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('landlord_dashboard/', views.landlord_dashboard, name='landlord_dashboard'),
    path('add_listing/', views.add_listing, name = 'add_listing'),
    path('pending_listings/',views.pending_listings, name = 'pending_listings'),
    path('approve_listing/<int:listing_id>',views.approve_listing, name = 'approve_listing'),
    path('reject_listing/<int:listing_id>',views.reject_listing, name = 'reject_listing'),  
    path('listing/<int:listing_id>/', views.listing_detail, name='listing_detail'),
    path('my-listings/', views.my_listings, name='my_listings'),
    path('edit-listing/<int:listing_id>/', views.edit_listing, name='edit_listing'),
    path('delete-listing/<int:listing_id>/', views.delete_listing, name='delete_listing'),

]