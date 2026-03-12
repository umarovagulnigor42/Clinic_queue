from rest_framework import serializers

from main.models import custom as models
import api.serializers.relations as rl 
class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Doctor
        exclude =("user",) 
    def to_representation(self, instance):
        data =super().to_representation(instance)
        data["service"]= rl.ServiceRelationSerializer(instance.service).data
        return data

class DoctorDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Doctor
        fields="__all__"

    def to_representation(self, instance):
        data =super().to_representation(instance)
        data["service"]= rl.ServiceRelationSerializer(instance.service).data
        return data