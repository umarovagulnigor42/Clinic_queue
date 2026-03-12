from rest_framework.viewsets import ModelViewSet
from main.models import custom as models

import api.serializers as serializer
class QueueModelViewSet(ModelViewSet):
    queryset = models.Queue.objects.all()
    serializer_class=serializer.QueueSerializer