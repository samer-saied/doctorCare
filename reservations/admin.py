from django.contrib import admin
from .models import Reservation, Visit,Calendar_setup




# class RadiologyTestAdmin(admin.ModelAdmin):
#     list_display = ["test_id", "name"]



# class MedicalTestAdmin(admin.ModelAdmin):
#     list_display = ["test_id", "name"]


# # Register your models here.
# admin.site.register(RadiologyTest ,RadiologyTestAdmin)
# admin.site.register(MedicalTest, MedicalTestAdmin)  # Reusing the same admin class for MedicalTest
admin.site.register(Reservation)
admin.site.register(Visit)
admin.site.register(Calendar_setup)