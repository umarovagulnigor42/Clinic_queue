from rest_framework.generics import (
    ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView, RetrieveAPIView )

from main.models import custom as models
import api.serializers as serializer

class DoctorListView(ListAPIView):
    queryset = models.Doctor.objects.all()
    serializer_class = serializer.DoctorSerializer


class DoctorCreateView(CreateAPIView):
    queryset = models.Doctor.objects.all()
    serializer_class = serializer.DoctorSerializer

class DoctorRetrieveView(RetrieveAPIView):
    queryset = models.Doctor.objects.all()
    serializer_class = serializer.DoctorDetailSerializer

class DoctorUpdateView(UpdateAPIView):
    queryset = models.Doctor.objects.all()
    serializer_class = serializer.DoctorSerializer

class DoctorDeleteView(DestroyAPIView):
    queryset = models.Doctor.objects.all()
    serializer_class = serializer.DoctorSerializer
