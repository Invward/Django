from datetime import date, timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from AccountApp.models import Doctor, Patient
from AppointmentApp.models import Appointment


class AppointmentAppTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create_user(
            username='rim12',
            password='password123',
            license_number='654321',
            phone='22334455',
        )
        self.patient = Patient.objects.create_user(
            username='AhmedBS',
            password='password123',
            national_id='12345678',
            phone='99887766',
            birth_date=date(1990, 1, 1),
        )
        self.other_patient = Patient.objects.create_user(
            username='other',
            password='password123',
            national_id='12345679',
            phone='99887765',
            birth_date=date(1992, 2, 2),
        )
        self.future_date = timezone.now() + timedelta(days=3)
        self.rdv = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=self.future_date,
            reason='Bilan',
        )

    def test_clean_future_date_only_on_create_or_date_change(self):
        past_rdv = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() - timedelta(days=1),
            reason='Ancien',
        )
        past_rdv.status = Appointment.Status.CONFIRMED
        past_rdv.full_clean()

        past_rdv.appointment_date = timezone.now() - timedelta(hours=2)
        with self.assertRaises(ValidationError):
            past_rdv.full_clean()

    def test_re_path_status_urls(self):
        self.assertEqual(self.client.get('/rdv/rendez-vous/confirme/').status_code, 200)
        self.assertEqual(self.client.get('/rdv/rendez-vous/en-attente/').status_code, 200)
        self.assertEqual(self.client.get('/rdv/rendez-vous/annule/').status_code, 200)
        self.assertEqual(self.client.get('/rdv/rendez-vous/inconnu/').status_code, 404)
        self.assertEqual(self.client.get('/rdv/rendez-vous/confirme/extra/').status_code, 404)
        self.assertEqual(self.client.get('/rdv/rendez-vous/Confirme/').status_code, 404)
        self.assertEqual(self.client.get('/rdv/rendez-vous/confirmetruc/').status_code, 404)

    def test_detail_rdv_patient_ownership(self):
        url_ok = reverse('detail_rdv', kwargs={'patient_id': self.patient.id, 'rdv_id': self.rdv.id})
        self.assertEqual(self.client.get(url_ok).status_code, 200)

        url_wrong = reverse(
            'detail_rdv',
            kwargs={'patient_id': self.other_patient.id, 'rdv_id': self.rdv.id},
        )
        self.assertEqual(self.client.get(url_wrong).status_code, 404)

    def test_generic_views_and_prendre_rdv(self):
        self.assertEqual(self.client.get(reverse('list_rdv')).status_code, 200)
        self.assertEqual(
            self.client.get(reverse('detail_rdv_generic', kwargs={'pk': self.rdv.pk})).status_code,
            200,
        )

        new_date = (timezone.now() + timedelta(days=10)).strftime('%Y-%m-%dT%H:%M')
        res = self.client.post(
            reverse('prendre_rdv', kwargs={'patient_id': self.patient.id}),
            {'doctor': self.doctor.id, 'appointment_date': new_date, 'reason': 'Controle'},
        )
        self.assertEqual(res.status_code, 302)
        self.assertTrue(
            Appointment.objects.filter(
                patient=self.patient,
                reason='Controle',
                status=Appointment.Status.PENDING,
            ).exists()
        )
