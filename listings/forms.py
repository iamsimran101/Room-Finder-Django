from django import forms
from .models import Listing


PROVINCE_CHOICES = [
    ('', 'Select Province'),  # Empty default option
    ('Province 1', 'Province 1'),
    ('Madhesh Province', 'Madhesh Province'),
    ('Bagmati Province', 'Bagmati Province'),
    ('Gandaki Province', 'Gandaki Province'),
    ('Lumbini Province', 'Lumbini Province'),
    ('Karnali Province', 'Karnali Province'),
    ('Sudurpashchim Province', 'Sudurpashchim Province'),
]

class ListingForm(forms.ModelForm):
    # Overrides the province field to use a dropdown with our hardcoded choices
    province = forms.ChoiceField(choices=PROVINCE_CHOICES, widget=forms.Select(attrs={'id': 'province-select'}))
    
    district = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'placeholder': 'e.g. Kathmandu, Lalitpur'}))

    class Meta:
        model = Listing
        fields = [
            'title', 'description', 'property_type', 'province',
            'district', 'city', 'monthly_rent', 'security_deposit', 'image'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe your property in detail...'}),
            'city': forms.TextInput(attrs={'placeholder': 'e.g. Kathmandu, Pokhara'}),
            'image': forms.FileInput(attrs={'accept': 'image/*'}),  
        }