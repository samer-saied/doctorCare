import datetime
from time import timezone
from django.db import models

# Create your models here.

class Patient(models.Model):
    patient_id = models.IntegerField( unique=True, primary_key=True, auto_created=True)
    name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=14)
    mobile = models.CharField(max_length=14)
    address = models.CharField(max_length=250)
    city = models.CharField(max_length=100,blank=True,)
    state = models.CharField(max_length=100,blank=True,)
    country = models.CharField(max_length=100)
    birth_date = models.DateField(blank=True, null=True)
    age = models.PositiveIntegerField()
    blood_group = models.CharField(max_length=10,blank=True,)
    marital_status = models.CharField(max_length=50)
    occupation = models.CharField(max_length=200,blank=True,)
    medical_history = models.TextField(blank=True, null=True)
    gender = models.CharField(max_length=200)
    email = models.EmailField(max_length=200 , blank=True, null=True)
    emergency_contact = models.CharField(max_length=200,blank=True, null=True)
    emergency_contact_phone = models.CharField(max_length=14,blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    

class EntryCheckList(models.Model):
    entry_id = models.IntegerField( unique=True, primary_key=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    entry_date = models.DateTimeField()
    pregnancy_status = models.CharField(max_length=100,blank=True, null=True)
    diabetes = models.BooleanField(default=False)
    blood_pressure = models.BooleanField(default=False)
    hypertension = models.BooleanField(default=False)
    heart_disease = models.BooleanField(default=False)
    allergies = models.TextField(blank=True, null=True)
    previous_surgeries = models.TextField(blank=True, null=True)
    family_history = models.TextField(blank=True, null=True)
    smoking = models.BooleanField(default=False)
    alcohol = models.BooleanField(default=False)
    drug_allergies = models.TextField(blank=True, null=True)
    current_medications = models.TextField(blank=True, null=True)
    weight = models.FloatField()
    height = models.FloatField()
    
    def __str__(self):
        return f"Entry for {self.patient.name} on {self.entry_date.strftime('%Y-%m-%d')}"
    
    def daily_checklist(self):
        return self.entry_date >= timezone.now() - datetime.timedelta(days=1)