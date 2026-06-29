from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
# Create your models here.
class CustomUser(AbstractUser):
    ADMIN="ADMIN"
    EMPLOYER='EMPLOYER'
    CANDIDATE='CANDIDATE'
    ROLE_CHOICES=[(ADMIN,"Admin"),(EMPLOYER,"Employer"),(CANDIDATE,"Candidate")]
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=16)
    role=models.CharField(max_length=20,choices=ROLE_CHOICES)
    is_verified=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "phone"]
    def __str__(self):
        return self.email