from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.   #model is for creating fields which will be after connected with a simple form 
class User(AbstractUser):
    ROLE_CHOICES = [
        ('tenant','Tenant'), #normal user 
        ('landlord','Landlord'),
        ('admin','Admin'),
    ]
    role = models.CharField(max_length = 10 , choices = ROLE_CHOICES, default = 'tenant') # for a field with multiple options we use choices just like here in role 
    phone = models.CharField(max_length = 15, blank = True , null = True) #blank is for form validation & null is for db 
    email_verified = models.BooleanField(default = False) #defualt = False is used to not directly verify the user id 

    def _str_(self):
        return self.username # without this part user will see User object(1) and not simran 