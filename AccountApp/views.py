from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from AccountApp.models import Speciality

# Create your views here.
def home(req, name):
    return HttpResponse(f"Hello {name}")

'''
def list_specialities(request):
    specialities = Speciality.objects.all()
    return render(request, "AccountApp/list_specialities.html", {"specialities": specialities})
'''

class list_specialitiesView(ListView):
    model = Speciality
    template_name = "AccountApp/list_specialities.html"
    context_object_name = "specialities"

class AddSpecialityView(CreateView):
    model = Speciality
    template_name = "AccountApp/form.html"
    fields = "__all__"
    success_url = reverse_lazy("list_specialities")

def detailSpeciality(req, id):
    try:
        speciality = Speciality.objects.get(pk=id)
        liste_doc = speciality.doctor.all()
    except Speciality.DoesNotExist:
        raise Http404("not found")
    return render(req, "AccountApp/detail_speciality.html", {"spec": speciality, "liste": liste_doc})
