
from django.db import models

from patients.models import Patient


# Create your models here.
RESERVATION_CHOICES = [
            ('online', 'Online Visit'),
            ('inperson', 'In-Person Visit'),
            ('phone', 'Phone Call'),
        ]

VISIT_CHOICES = [
            ('New', 'New'),
            ('Follow-up', 'Follow-up'),
        ]


class Reservation(models.Model):
    reservation_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    reserved_by = models.CharField(max_length=200, default="User Test")
    visit_type = models.CharField( max_length=50,
            choices=RESERVATION_CHOICES,
            default='online')
    associated_visit = models.CharField(max_length=200, default="associated_visit user")
    proposed_entry = models.DateTimeField()
    proposed_exit = models.DateTimeField()

    def __str__(self):
        return f"Reservation {self.reservation_id} / {self.patient}"


class Calendar_setup(models.Model):
    id = models.AutoField(primary_key=True)
    standard_visit_time = models.TimeField()
    over_booking = models.BooleanField(blank=True, default=True)
    week_startday = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f"Calendar Setup {self.id}"


class Visit(models.Model):
    visit_id = models.AutoField(primary_key=True)
    visit_type = models.CharField( max_length=50,
            choices=VISIT_CHOICES,
            default='New')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    reservation_entry = models.DateTimeField()
    actual_entry = models.DateTimeField()
    actual_exit = models.DateTimeField()

    def __str__(self):
        return f"Visit {self.visit_id} for {self.patient}"
