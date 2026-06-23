from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class Customer(AbstractUser):
    password1 = models.CharField(max_length=20)
    password2 = models.CharField(max_length=20)