from datetime import timezone

from django.db import models

from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,MaxLengthValidator, RegexValidator

number_validator=RegexValidator(
    regex= r"^\d{8}$"
    message="le numero de tel doit contenir exactement 8 chiffres"
)

# Create your models here.
class User(AbstractUser):
    pass

class Doctor(User):
    Licencse_number = models.Charfield(max_length=6,unique=True)
    phone = models.CharField(max_lenght=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialites = models.ManyToManyField(
        "AccountApp.Speciality",
        related_name="doctor"
    )
        
def validate_birth_date(v):
    if v>=timezone.localdate():
        raise ValidationError("date invalide")
class Patient(User):
    national_id = models.Charfield(max_length=8,unique=True)
    phone = models.CharField(max_lenght=8,validators=[
        number_validator
    ])
    birth_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
           

class Speciality(models.Model):
    name = models.CharField(max_lenght=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctors = models.ManyToManyField(
        "AccountApp.Doctor",
        related_name="speciality"
    )
        