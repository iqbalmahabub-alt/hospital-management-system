from rest_framework import viewsets
from rest_framework.permissions import BasePermission

from .models import Prescription
from .serializers import PrescriptionSerializer

class PrescriptionPermission(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        if view.action in ['list', 'retrieve']:
            return request.user.role in ['admin', 'doctor', 'patient', 'receptionist']

        return request.user.role == 'doctor'


class PrescriptionViewSet(viewsets.ModelViewSet):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer
    permission_classes = [PrescriptionPermission]
    
    def get_queryset(self):
        user = self.request.user

        if user.role == 'doctor':
            return Prescription.objects.filter(doctor__user=user)

        if user.role == 'patient':
            return Prescription.objects.filter(patient__user=user)

        return self.queryset