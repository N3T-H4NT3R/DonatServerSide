from django.contrib import admin
from . import models
# Register your models here.



admin.site.register(models.Patient)
admin.site.register(models.Donation)
admin.site.register(models.Patient_Account)