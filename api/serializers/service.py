from rest_framework import serializers

from main.models import custom as models

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Service
        fields="__all__" 