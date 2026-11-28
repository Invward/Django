from django.core.exceptions import ValidationError
from django.utils import timezone

from django.db import models
from AccountApp.models import Doctor, Patient
# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(blank=True, upload_to='perscriptions/')
    class Status(models.TextChoices):
        PENDING = "PENDING", "En attente"
        CONFIRMED = "CONFIRMED", "Confirmé" 
        CANCELLED = "CANCELLED", "Annulé"
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="appointements")
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointements")
    def clean(self):
        modified_date = self._state.adding or (
            Appointment.objects.filter(
                pk=self.pk, appointment_date=self.appointment_date
            ).exists()
        )
        if self.appointment_date and self.appointment_date <= timezone.now():
            raise ValidationError("date n'est pas valide: < à date d'aujourd'hui")

    class Meta:
        ordering = ["-appointment_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unicite_doctor_date",
                violation_error_message="Ce docteur possède déjà un rendez-vous à cette date",
            )
        ]

    def __str__(self):
        return f"le rdv est pour la raison {self.reason}"
            