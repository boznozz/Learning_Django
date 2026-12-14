from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.

#here we gonna create our own phone validator
phone_validator = RegexValidator(
    r'^\d{8}$'
    'le phone doit avoir length 8 et only numbers'
)

cin_validator = RegexValidator(
    r'^\d{8}$'
    'le cin doit avoir length 8 et only numbers'
)

def validate_birth_date(value):
    if value >= timezone.now().localdate():
        raise ValidationError("La date de naissance doit être moch lyouma")

class User(AbstractUser):
    pass

class Doctor(User):
    license_number = models.CharField(
        max_length=6, unique=True, #hedha coté client, we have to add contraintes aussi coté serveur = backend 3ana haja esmha validators:
        validators= [MinLengthValidator(6)] # tsir el check wel vaidation coté serveur moch coté el client kodemou
        ) 
    
    #there are 2 types of validators, default already existing onesn like the MinLengthValidator, AND the  custom made.  
    #in the phone attribute we gonna create our own custom validator, a.i. the 8 length and only numbers with the Regex
    
    phone = models.CharField(max_length=8,validators=[phone_validator])

    specialties=models.ManyToManyField('Specialty', related_name='doctors') #Doctor aandou barcha specialties, wkitzid related_name= docs yaani Specialty aandha barcha doctors too to make it 2 way relation.

    class Meta: #affichage mbaad partie admin+in general kifh el ordering u can add it.
        verbose_name = 'Doctor'
    def __str__(self): #ywali yaffichi first w last name.
        return f"Doctor{self.first_name} - {self.last_name}"

class Specialty(models.Model):
    name=models.CharField(unique=True)

class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, validators=[cin_validator])
    phone = models.CharField(max_length=8, validators=[phone_validator])

    birth_date = models.DateField(validators=[validate_birth_date])
    

