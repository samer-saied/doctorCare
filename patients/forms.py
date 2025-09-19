# doctorCare/patients/forms.py
from .models import Patient
from django.forms import ModelForm, Textarea


# class PatientForm(ModelForm):
#     class Meta:
#         model = Patient
#         fields = ["name","phone_number", "mobile","address","age","email"]
#         widgets = {
#             "name": Textarea(attrs={"cols": 80, "rows": 20}),
#         }
        




from django import forms


class PatientForm(forms.Form):
    name = forms.CharField(label="name", max_length=100)
    phone_number = forms.CharField(label="phone_number", max_length=100)
    mobile = forms.CharField(label="mobile", max_length=100)
    address = forms.CharField(label="address", max_length=100)
    country = forms.CharField(label="country", max_length=100)
    age = forms.IntegerField(label="age")
    marital_status = forms.CharField(label="marital_status")
    gender = forms.CharField(label="gender")
