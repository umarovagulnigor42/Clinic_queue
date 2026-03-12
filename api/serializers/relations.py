from rest_framework import serializers

from main.models import custom as models

class ServiceRelationSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Service
        fields=("id", "name")