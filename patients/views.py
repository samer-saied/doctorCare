from django.shortcuts import get_object_or_404, redirect, render

from .forms import PatientForm
import datetime

from .models import Patient, EntryCheckList
from django.contrib import messages

def index(request):
    patients_list =Patient.objects.all().order_by('-created_at','-patient_id')
    print(patients_list)
    context = {"patients": patients_list}
    return render(request, "patients/index.html", context)

def get_patient(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    entry_checklist = EntryCheckList.objects.filter(patient=patient)
    context = {
        "patient": patient,
        "entry_checklist": entry_checklist
    }
    return render(request, "patients/patient_detail.html", context)

def delete_patient(request, patient_id):
    try:
        patient = get_object_or_404(Patient, pk=patient_id)
        patient_name = patient.name  # Store name before deletion for message
        patient.delete()
        messages.success(request, f"Patient {patient_name} was deleted successfully!")
        return redirect('/patients/')  # Change to this
    except Exception as e:
        messages.error(request, f"Error deleting patient: {str(e)}")
        return redirect('patients:get_patient', patient_id=patient_id)    

def create_patient(request):
    print("Creating a new patient")

    if request.method == "POST":
        form = PatientForm(request.POST) 
        print(request.POST)
        if form.is_valid():
            try:
                patient = Patient(
                    patient_id=200,
                    name=form.cleaned_data['name'],
                    phone_number=form.cleaned_data['phone_number'],
                    mobile=form.cleaned_data['mobile'],
                    address=form.cleaned_data['address'],
                    country=form.cleaned_data['country'],
                    age=form.cleaned_data['age'],
                    marital_status=form.cleaned_data['marital_status'],
                    gender=form.cleaned_data['gender'],
                    created_at=datetime.datetime.now(),
              
                )
                patient.save()
                print(patient)   
                messages.success(request, f"Patient {patient} created successfully!")
                return redirect("../",)
            except Exception as e:
                error_message = f"An error occurred while saving the patient: {str(e)}"
                return render(request, "patients", {"form": form, "error_message": error_message})  
        else:
            error_message = "There was an error creating the patient. Please check the form and try again."
            return render(request,"patients/create.html", {"form": form.errors, "error_message": error_message})
    else:
        form = PatientForm()
    
    return render(request, "patients/create.html", {"form": form})