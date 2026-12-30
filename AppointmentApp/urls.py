from django.urls import path, re_path

from AppointmentApp.views import (
    DetailRdv,
    DetailRdvView,
    ListRdvView,
    PrendreRdv,
    list_rdv_by_status,
)

urlpatterns = [
    path('', ListRdvView.as_view(), name='list_rdv'),
    path('detail/<int:pk>/', DetailRdvView.as_view(), name='detail_rdv_generic'),
    path('<int:patient_id>/nouveau/', PrendreRdv.as_view(), name='prendre_rdv'),
    path('<int:patient_id>/<int:rdv_id>/', DetailRdv, name='detail_rdv'),
    re_path(
        r'^rendez-vous/(?P<status>en-attente|confirme|annule)/$',
        list_rdv_by_status,
        name='rdv_by_status',
    ),
]
