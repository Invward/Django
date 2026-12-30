from django.urls import path

from AccountApp.views import (
    AnnulerRdv,
    DeleteRdv,
    DetailMedecin,
    ListMedecin,
    ListPatient,
    MesRdv,
    UpdateRdv,
    bonjour,
)

urlpatterns = [
    path('bonjour/<str:classe>/', bonjour, name='bonjour'),
    path('medecins/', ListMedecin.as_view(), name='list_medecins'),
    path('medecins/<int:id>/', DetailMedecin, name='detail_medecin'),
    path('patients/', ListPatient.as_view(), name='list_patients'),
    path('patients/<int:patient_id>/rdv/', MesRdv, name='mes_rdv'),
    path('patients/rdv/<int:pk>/modifier/', UpdateRdv.as_view(), name='update_rdv'),
    path('patients/rdv/<int:pk>/annuler/', AnnulerRdv, name='annuler_rdv'),
    path('patients/rdv/<int:pk>/supprimer/', DeleteRdv.as_view(), name='delete_rdv'),
]
