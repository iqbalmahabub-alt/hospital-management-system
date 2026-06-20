from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source='doctor.user.get_full_name', read_only=True)
    patient_name = serializers.CharField(source='patient.user.get_full_name', read_only=True)

    class Meta:
        model = Appointment
        fields = '__all__'

    def validate(self, data):
        doctor = data.get('doctor', getattr(self.instance, 'doctor', None))
        appointment_date = data.get('appointment_date', getattr(self.instance, 'appointment_date', None))
        appointment_time = data.get('appointment_time', getattr(self.instance, 'appointment_time', None))

        exists = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time
        )

        if self.instance:
            exists = exists.exclude(id=self.instance.id)

        if exists.exists():
            raise serializers.ValidationError(
                "Doctor already has an appointment at this time."
            )

        return data