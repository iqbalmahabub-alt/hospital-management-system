from django.db import models
from patients.models import Patient
from appointments.models import Appointment


class Bill(models.Model):
    STATUS_CHOICES = (
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
    )

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='bills')
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='bill')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unpaid')
    billing_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Bill #{self.id} - {self.patient} - {self.status}"
