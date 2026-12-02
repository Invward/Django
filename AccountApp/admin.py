from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AccountApp.models import Doctor, Patient, Speciality, User
from AppointmentApp.models import Appointment


@admin.register(User)
class UserAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Information", {
            "fields": ("email", "first_name", "last_name")
        }),
    )


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


@admin.register(Doctor)
class DoctorPersoClass(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "license_number", "phone", "is_active")
    search_fields = ("username", "first_name", "last_name", "license_number")
    list_filter = ("is_active", "specialites")
    filter_horizontal = ("specialites",)
    inlines = [AppointmentStacked]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientPersoClass(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "national_id", "phone", "birth_date")
    search_fields = ("username", "first_name", "last_name", "national_id")
    list_filter = ("is_active", "birth_date")
    inlines = [AppointmentStacked]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


@admin.register(Speciality)
class SpecialityPersoClass(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at")
    search_fields = ("name",)
    ordering = ("name",)
