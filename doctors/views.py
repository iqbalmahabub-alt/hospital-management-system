from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated

from .models import Doctor
from .serializers import DoctorSerializer
from accounts.permissions import IsAdmin


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAdmin]

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        'user__first_name',
        'user__last_name',
        'specialization',
        'department__name'
    ]

    ordering_fields = [
        'consultation_fee',
        'experience_years'
    ]
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]

        return [IsAdmin()]