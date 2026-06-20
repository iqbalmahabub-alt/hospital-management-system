from rest_framework import viewsets
from .models import Patient
from .serializers import PatientSerializer
from .permissions import AdminReceptionistOrPatient


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [AdminReceptionistOrPatient]
    
    def get_queryset(self):

        user = self.request.user

        if user.role == 'patient':
            return Patient.objects.filter(user=user)

        return Patient.objects.all()