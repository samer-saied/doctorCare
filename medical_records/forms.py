# doctorCare/patients/forms.py
from django import forms
from .models import MedicalTest, RadiologyTest

class RadiologyForm(forms.ModelForm):
    class Meta:
        model = RadiologyTest
        fields = [ "name","type"]
        
class MedicalTestForm(forms.ModelForm):
    class Meta:
        model = MedicalTest
        fields = [ "name","type"]