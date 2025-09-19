from django.urls import path
from . import views


urlpatterns = [
    # path("<int:test_id>/", views.get_radio_test, name="get_radiology_test"),
    # path("create/", views.create_radiology_test, name="create_radiology_test"),
    path("", views.index, name="radiology_test_index"),
    path("create/", views.create_Radiology, name="create_radiology_test"),
]