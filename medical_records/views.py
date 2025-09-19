from pyexpat.errors import messages
from django.shortcuts import redirect, render

from .forms import RadiologyForm
from .models import RadiologyTest, MedicalTest

# Create your views here.

def index(request):
    return render(request, 'radiologytest/index.html')






def create_Radiology(request):

    if request.method == "POST":
        form = RadiologyForm(request.POST) 
        if form.is_valid():
            try:
                RadiologyTest = form.save()
                messages = f"RadiologyTest {RadiologyTest.name} created successfully!"
                return render(request,"radiology/create.html",{"messages" :messages})
            except Exception as e:
                error_message = f"An error occurred while saving the RadiologyTest: {str(e)}"
                return render(request, "radiology/create.html", {"form": form, "error_message": error_message})   
        else:
            error_message = "There was an error creating the Ragiology Record. Please check the form and try again."
            return render(request, "radiology/create.html", {"form": form, "error_message": error_message})
    else:
        form = RadiologyForm()
    
    return render(request, "radiology/create.html", {"form": form})