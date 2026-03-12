from django.contrib import admin
from main.models import custom as models
# Register your models here.

admin.site.register(models.Doctor)
admin.site.register(models.CustomUser)