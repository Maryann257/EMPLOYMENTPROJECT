from django.db import models

# Create your models here.

class Registration(models.Model):
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    password = models.CharField(max_length=100)  # Note: In production, use proper password hashing
    confirmpassword = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)
    country = models.CharField(max_length=100, blank=True, default="")

    def __str__(self):
        return f"{self.fname} {self.lname}"