from django import forms

from django.contrib.auth.forms import UserCreationForm
from main.models import custom as models

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = models.CustomUser
        fields = UserCreationForm.Meta.fields

class DoctorModelForm(forms.ModelForm):
    class Meta:
        model = models.Doctor
        fields="__all__"   

class ServiceModelForm(forms.ModelForm):
    class Meta:
        model= models.Service
        fields = "__all__"

