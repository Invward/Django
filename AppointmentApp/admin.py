from django.contrib import admin

from AppointmentApp.models import Appointment

# Register your models here.
#admin.site.register(Appointment)
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    list_display = ("reason", "status")
    list_filter = ("status",)
    list_editable = ("status",)
    search_fields = ("reason",)
    ordering = ("-appointment_date",)
    fieldsets = (
        ("Duration", {
            "fields": ("reason", "status", "prescription")
        }),
        ("Date+Duration", {
            "fields": ("appointment_date", "doctor", "patient")
        }),
    )
#admin.register(Appointment)

