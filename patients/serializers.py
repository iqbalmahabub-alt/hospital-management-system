from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = Patient
        fields = '__all__'