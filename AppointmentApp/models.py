from django.db import models
from AccountApp import Doctor,Patient
# Create your models here.
class Appointment(models.model):
    reason = models.TextField()
    prescription = models.Filefield(blank=True,upload_to='perscriptions/')
    class Status(models.TextChoices):
        PENDING = "PENDING","En attente"
        CONFIRMED = "CONFIRMED","Confirmé" 
        CANCELLED = "CANCELLED","Annulé"
    Status = models.CharField(max_length=10,choices=Status.choices,default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE,related_name="appointements")
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE,related_name="appointements")
        