from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserRegistrationForm(UserCreationForm):   
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15, required=False)
    role = forms.ChoiceField(choices=[('tenant', 'Tenant'), ('landlord', 'Landlord')], widget=forms.RadioSelect)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'role', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.phone = self.cleaned_data['phone']
        user.role = self.cleaned_data['role']
        # email_verified stays False until OTP
        if commit:
            user.save()
        return user
# forms.py is simply for creating a form with otp and after it is connected with views and it's register method 