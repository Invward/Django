from datetime import date, timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from AccountApp.models import Doctor, Patient, Specialty
from AppointmentApp.models import Appointment


class AccountAppTests(TestCase):
    def setUp(self):
        self.specialty = Specialty.objects.create(name='Cardiologie')
        self.doctor = Doctor.objects.create_user(
            username='dr_ahmed',
            password='password123',
            first_name='Ahmed',
            last_name='Ben',
            license_number='123456',
            phone='12345678',
        )
        self.doctor.specialties.add(self.specialty)
        self.patient = Patient.objects.create_user(
            username='emna',
            password='password123',
            first_name='Emna',
            last_name='Trabelsi',
            national_id='87654321',
            phone='87654321',
            birth_date=date(1995, 5, 10),
        )
        self.future_date = timezone.now() + timedelta(days=2)
        self.rdv = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=self.future_date,
            reason='Consultation',
        )

    def test_patient_birth_date_must_be_in_past(self):
        p = Patient(
            username='bad_patient',
            national_id='11223344',
            phone='11223344',
            birth_date=timezone.localdate(),
        )
        with self.assertRaises(ValidationError):
            p.full_clean()

    def test_bonjour_view(self):
        response = self.client.get(reverse('bonjour', kwargs={'classe': '3ALINFO1'}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Bonjour 3ALINFO1')

    def test_list_and_detail_medecin(self):
        res_list = self.client.get(reverse('list_medecins'))
        self.assertEqual(res_list.status_code, 200)
        self.assertContains(res_list, 'dr_ahmed')
        self.assertContains(res_list, 'Cardiologie')

        res_detail = self.client.get(reverse('detail_medecin', kwargs={'id': self.doctor.id}))
        self.assertEqual(res_detail.status_code, 200)
        self.assertContains(res_detail, 'emna')

        res_404 = self.client.get(reverse('detail_medecin', kwargs={'id': 9999}))
        self.assertEqual(res_404.status_code, 404)

    def test_list_patient_and_mes_rdv(self):
        res_patients = self.client.get(reverse('list_patients'))
        self.assertEqual(res_patients.status_code, 200)
        self.assertContains(res_patients, 'emna')

        res_rdv = self.client.get(reverse('mes_rdv', kwargs={'patient_id': self.patient.id}))
        self.assertEqual(res_rdv.status_code, 200)
        self.assertContains(res_rdv, '30 min')
        self.assertContains(res_rdv, 'En attente')

    def test_update_annuler_delete_rdv(self):
        new_date = (timezone.now() + timedelta(days=5)).strftime('%Y-%m-%d %H:%M:%S')
        res_update = self.client.post(
            reverse('update_rdv', kwargs={'pk': self.rdv.pk}),
            {'appointment_date': new_date, 'reason': 'Suivi'},
        )
        self.assertEqual(res_update.status_code, 302)
        self.rdv.refresh_from_db()
        self.assertEqual(self.rdv.reason, 'Suivi')

        res_cancel = self.client.post(reverse('annuler_rdv', kwargs={'pk': self.rdv.pk}))
        self.assertEqual(res_cancel.status_code, 302)
        self.rdv.refresh_from_db()
        self.assertEqual(self.rdv.status, Appointment.Status.CANCELLED)

        res_update_cancelled = self.client.get(reverse('update_rdv', kwargs={'pk': self.rdv.pk}))
        self.assertEqual(res_update_cancelled.status_code, 404)

        res_delete = self.client.post(reverse('delete_rdv', kwargs={'pk': self.rdv.pk}))
        self.assertRedirects(res_delete, reverse('list_patients'))
        self.assertFalse(Appointment.objects.filter(pk=self.rdv.pk).exists())
