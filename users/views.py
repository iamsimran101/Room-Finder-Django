from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserRegistrationForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # For now, just logging the user in 
            messages.success(request, f"Account created for {user.username}! Please verify your email.")
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'users/register.html', {'form': form})

# after creating register it is then imported to the urls 

@login_required    # a welcome message will be displayed on the screen after we login to our desired role 
def role_redirect(request):
    if request.user.role == 'landlord':
        return redirect('landlord_dashboard')
    elif request.user.role == 'admin':
        return redirect('admin_dashboard')
    else:  # tenant
        return redirect('homepage')