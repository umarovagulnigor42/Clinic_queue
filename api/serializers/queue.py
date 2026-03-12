from rest_framework import serializers
from main.models import custom as models

class QueueSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Queue
        fields ="__all__"