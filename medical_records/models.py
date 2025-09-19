from django.db import models


class RadiologyTest(models.Model):
    test_id = models.IntegerField( unique=True, primary_key=True)
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=250)
  
    def __str__(self):
        return self.name
  


class MedicalTest(models.Model):
    test_id = models.IntegerField( unique=True, primary_key=True)
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=250)
  
    def __str__(self):
        return self.name
  
