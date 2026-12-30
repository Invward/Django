from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.models import Patient
from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment


STATUS_MAP = {
    'en-attente': Appointment.Status.PENDING,
    'confirme': Appointment.Status.CONFIRMED,
    'annule': Appointment.Status.CANCELLED,
}


def list_rdv_by_status(request, status):
    mapped_status = STATUS_MAP[status]
    appointments = Appointment.objects.filter(status=mapped_status)
    return render(
        request,
        'AppointmentApp/list_rdv.html',
        {'appointments': appointments, 'status': status},
    )


def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    return render(request, 'AppointmentApp/detail_rdv.html', {'rdv': rdv})


class ListRdvView(ListView):
    model = Appointment
    template_name = 'AppointmentApp/list_rdv.html'
    context_object_name = 'appointments'


class DetailRdvView(DetailView):
    model = Appointment
    template_name = 'AppointmentApp/detail_rdv.html'
    context_object_name = 'rdv'


class PrendreRdv(CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'AppointmentApp/prendre_rdv.html'

    def form_valid(self, form):
        patient = get_object_or_404(Patient, pk=self.kwargs['patient_id'])
        form.instance.patient = patient
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('mes_rdv', kwargs={'patient_id': self.kwargs['patient_id']})
