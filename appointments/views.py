from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Appointment
from .serializers import AppointmentSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['doctor', 'patient', 'appointment_date', 'status']

    def get_queryset(self):
        user = self.request.user

        if user.role == 'doctor':
            return Appointment.objects.filter(doctor__user=user)

        if user.role == 'patient':
            return Appointment.objects.filter(patient__user=user)

        return Appointment.objects.all()