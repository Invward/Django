from django.urls import path
from .views import AddSpecialityView, detailSpeciality, home, list_specialitiesView

urlpatterns = [
    path("home/<str:name>/", home, name="homePage"),
    path("specialities/", list_specialitiesView.as_view(), name="list_specialities"),
    path("specialities/<int:id>/", detailSpeciality, name="speciality_by_id"),
    path("specialities/create/", AddSpecialityView.as_view(), name="add_speciality"),
]