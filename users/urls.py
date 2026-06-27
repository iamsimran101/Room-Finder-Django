from django.urls import path
from django.contrib.auth import views as auth_views
from . import views 

urlpatterns = [
       path('register/', views.register, name='register'), #after creating this url we need to connect it to projects urls 
       path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
       path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
       path('redirect/', views.role_redirect, name='role_redirect'),
]