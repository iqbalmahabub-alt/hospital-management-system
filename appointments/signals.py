from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Appointment


@receiver(post_save, sender=Appointment)
def generate_bill(sender, instance, created, **kwargs):

    if instance.status == 'completed':

        # Import here to avoid circular import
        from billing.models import Bill

        Bill.objects.get_or_create(
            appointment=instance,
            patient=instance.patient,
            amount=instance.doctor.consultation_fee
        )