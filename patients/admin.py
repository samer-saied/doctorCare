from django.contrib import admin

# Register your models here.

admin.site.site_header = "DoctorCare Admin"
admin.site.site_title = "DoctorCare Admin Portal"
admin.site.index_title = "Welcome to DoctorCare Admin Portal"

from .models import Patient , EntryCheckList

class PatientAdmin(admin.ModelAdmin):
    list_display = ["patient_id", "name","mobile","gender"]
    list_filter = ["created_at", "updated_at"]
    search_fields = ["name", "patient_id", "mobile"]
    ordering = ["patient_id"]
    list_per_page = 20
    fieldsets = [
        ("Personal informations", {"fields": ["patient_id", "name","gender",  "phone_number", "mobile","email", "occupation", "address", "city", "state", "country", "birth_date", "age"]}),
        ("Medical informations", {"fields": ["blood_group", "marital_status", "medical_history"]}),
        ("Contact info", {"fields": ["emergency_contact","emergency_contact_phone"]}),
    ]






admin.site.register(Patient,PatientAdmin)
admin.site.register(EntryCheckList)
