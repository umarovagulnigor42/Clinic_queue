from rest_framework.viewsets import ModelViewSet
from main.models import custom as models

import api.serializers as serializer
class ServiceModelViewSet(ModelViewSet):
    queryset = models.Service.objects.all()
    serializer_class=serializer.ServiceSerializer