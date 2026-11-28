from django.utils import timezone
from django.core.exceptions import ValidationError

from django.db import models

from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator,MaxLengthValidator, RegexValidator

number_validator=RegexValidator(
    regex= r"^\d{8}$",
    message="le numero de tel doit contenir exactement 8 chiffres"
)

# Create your models here.
class User(AbstractUser):
    pass

class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True)
    phone = models.CharField(max_length=8, validators=[number_validator])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialites = models.ManyToManyField(
        "accounts.Speciality",
        related_name="doctor"
    )
    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"
        
def validate_birth_date(v):
    if v >= timezone.localdate():
        raise ValidationError("date invalide")
    
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True)
    phone = models.CharField(max_length=8, validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
           

class Speciality(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        verbose_name = "Speciality"
        verbose_name_plural = "Specialities"
    def __str__(self):
        return self.name
        