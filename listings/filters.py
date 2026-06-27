from django import forms

class ListingFilterForm(forms.Form):
    province = forms.ChoiceField(
        choices=[('', 'All Provinces')] + [
            ('Province 1', 'Province 1'),
            ('Madhesh Province', 'Madhesh Province'),
            ('Bagmati Province', 'Bagmati Province'),
            ('Gandaki Province', 'Gandaki Province'),
            ('Lumbini Province', 'Lumbini Province'),
            ('Karnali Province', 'Karnali Province'),
            ('Sudurpashchim Province', 'Sudurpashchim Province'),
        ],
        required=False,
        widget=forms.Select(attrs={'id': 'province-filter'})
    )
    district = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'e.g. Kathmandu', 'id': 'district-filter'})
    )
    min_price = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'placeholder': 'Min NPR'})
    )
    max_price = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'placeholder': 'Max NPR'})
    )
    keyword = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Search by keyword...', 'style': 'width: 300px;'})
    )