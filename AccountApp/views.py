from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import DeleteView, ListView, UpdateView

from AccountApp.models import Doctor, Patient
from AppointmentApp.models import Appointment


def bonjour(request, classe):
    return HttpResponse(f'Bonjour {classe}')


class ListMedecin(ListView):
    model = Doctor
    ordering = ['username']
    template_name = 'AccountApp/list_medecins.html'
    context_object_name = 'medecins'


def DetailMedecin(request, id):
    medecin = get_object_or_404(Doctor, pk=id)
    appointments = medecin.appointments.select_related('patient').all()
    return render(
        request,
        'AccountApp/detail_medecin.html',
        {'medecin': medecin, 'appointments': appointments},
    )


class ListPatient(ListView):
    model = Patient
    ordering = ['username']
    template_name = 'AccountApp/list_patients.html'
    context_object_name = 'patients'


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    appointments = Appointment.objects.filter(patient=patient).select_related('doctor')
    return render(
        request,
        'AccountApp/mes_rdv.html',
        {'patient': patient, 'appointments': appointments},
    )


class UpdateRdv(UpdateView):
    model = Appointment
    fields = ['appointment_date', 'reason']
    queryset = Appointment.objects.filter(status=Appointment.Status.PENDING)
    template_name = 'AccountApp/update_rdv.html'

    def get_success_url(self):
        return reverse_lazy('mes_rdv', kwargs={'patient_id': self.object.patient_id})


@require_POST
def AnnulerRdv(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk)
    rdv.status = Appointment.Status.CANCELLED
    rdv.save()
    return redirect('mes_rdv', patient_id=rdv.patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = 'AccountApp/delete_rdv.html'
    success_url = reverse_lazy('list_patients')
