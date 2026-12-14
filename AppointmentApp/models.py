from django.db import models
from django.core.validators import ValidationError, FileExtensionValidator
from django.utils import timezone

def validate_appointment_date(value):
    if value < timezone.now().localdate():
        raise ValidationError("La date de l'appointment doit être dans le futur")

# Create your models here.
class Appointment(models.Model):

    class Status(models.TextChoices):
        PENDING = 'Pending', 'en cours'
        CONFIRMED = 'Confirmed', 'confirmé'
        CANCELLED = 'Cancelled', 'annulé'

    reason = models.TextField()
    prescription = models.FileField(upload_to='prescriptions/',blank=True, null=True, 
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])])

    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes=models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField(validators=[validate_appointment_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')

    class Meta:
        ordering = ['-appointment_date']
        constraints = [ 
            models.UniqueConstraint(fields=['doctor', 'appointment_date'], name='unique_appointment_per_doctor')
        ]






