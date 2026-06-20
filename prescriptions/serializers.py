from rest_framework import serializers
from .models import Prescription, PrescriptionMedicine


class PrescriptionMedicineSerializer(serializers.ModelSerializer):
    medicine_name = serializers.CharField(source='medicine.name', read_only=True)

    class Meta:
        model = PrescriptionMedicine
        fields = [
            'id', 'medicine', 'medicine_name',
            'dosage', 'duration', 'instructions'
        ]


class PrescriptionSerializer(serializers.ModelSerializer):
    prescription_medicines = PrescriptionMedicineSerializer(many=True)

    class Meta:
        model = Prescription
        fields = [
            'id', 'appointment', 'doctor', 'patient',
            'diagnosis', 'notes', 'created_at',
            'prescription_medicines'
        ]

    def create(self, validated_data):
        medicines_data = validated_data.pop('prescription_medicines')
        prescription = Prescription.objects.create(**validated_data)

        for medicine_data in medicines_data:
            PrescriptionMedicine.objects.create(
                prescription=prescription,
                **medicine_data
            )

        return prescription