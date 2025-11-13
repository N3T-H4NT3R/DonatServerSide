from django.db import models

# Create your models here.



class Patient(models.Model):
    photo = models.ImageField(upload_to="patient")
    full_name = models.CharField(max_length=50)
    needed_amount = models.DecimalField(max_digits=10, decimal_places=2)
    current_amount = models.DecimalField(default=0, max_digits=10, decimal_places=2)
    patient_type = models.CharField(max_length=250)
    started_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name

class Patient_Account(models.Model):
    name = models.CharField(max_length=50)
    account_name = models.CharField(max_length=50)
    number = models.CharField(max_length=20)

    def __str__(self):
        return self.account_name

class Donation(models.Model):
    full_name = models.CharField(max_length=50)
    email_address = models.EmailField(max_length=50, blank=True, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    screenshot = models.ImageField(upload_to="transactions")
    is_verified = models.BooleanField(default=False)
    is_public = models.BooleanField(default=False)
    hear_from = models.CharField(max_length=50, blank=True, null=True)
    donated_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name