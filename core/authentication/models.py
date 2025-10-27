from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True)
    auth_provider = models.CharField(max_length=255, default='email')
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
