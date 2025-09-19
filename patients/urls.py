from django.urls import path

from . import views

urlpatterns = [
    path("<int:patient_id>/", views.get_patient, name="get_patient"),
    path("create/", views.create_patient, name="create_patient"),
    path('delete/<int:patient_id>/', views.delete_patient, name='delete_patient'),
    path("", views.index, name="index_patient"),
]