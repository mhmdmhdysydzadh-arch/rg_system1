from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):

    ROLE_CHOICES = (
        ('manager', 'مدیر پروژه'),
        ('supervisor', 'ناظر پروژه'),
        ('consultant', 'مشاور'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"