from django.shortcuts import render
from .models import Reservation
from django.http import HttpResponse
from django.core.serializers import serialize
import json


def index(request):
    reservations = Reservation.objects.select_related('patient').all()
    reservations_list = [
        {
            'reservation_id': r.reservation_id,
            'title': r.patient.name,
            'created_at': r.created_at.strftime('%Y-%m-%dT%H:%M:%S'),
            'start': r.proposed_entry.strftime('%Y-%m-%dT%H:%M:%S'),
            'end': r.proposed_exit.strftime('%Y-%m-%dT%H:%M:%S'),
        }
        for r in reservations
]
    return render(request, "reservations/index.html",
                {'reservations_json': json.dumps(reservations_list)}
                )

