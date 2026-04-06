from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    username=models.CharField(max_length=40, unique=True)
    email=models.EmailField(unique=True, blank=False)
    phone=models.CharField(max_length=15)
    surname=models.CharField(max_length=16, blank=True)

    USERNAME_FIELD='email'

    REQUIRED_FIELDS=['username', 'phone']
