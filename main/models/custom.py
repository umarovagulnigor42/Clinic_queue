from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('client', 'Client'),
        ('doctor', 'Doctor'),
        ('admin', 'SuperAdmin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, )

class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Doctor(models.Model):
    username = models.CharField(max_length=100, null=True, blank=True)
    password = models.CharField(max_length=50, null=True, blank=True)
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="doctors_patient", null=True, blank=True)
    service = models.ForeignKey(Service, models.CASCADE)
    f_name = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(default=1)

    def get_waiting_count(self):
        return self.patient_queue.filter(status="waiting").count()

class Queue(models.Model):
    STATUS_CHOICES = (
        ('waiting' , 'Kutilmoqda'),
        ('done', 'Bajarildi'),
    )
    client = models.ForeignKey(CustomUser, models.CASCADE, related_name="users")
    doctor = models.ForeignKey(Doctor,models.CASCADE, related_name='patient_queue')
    number = models.PositiveIntegerField()
    status = models.CharField(max_length=20 , choices=STATUS_CHOICES, default='waiting')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
