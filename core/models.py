from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.


class User(AbstractUser):
    email = models.EmailField(unique=True)
    groups = models.ManyToManyField(
        'auth.Group', related_name='core_users', blank=True)
    user_permissions = models.ManyToManyField(
        'auth.Permission', related_name='core_users', blank=True)
