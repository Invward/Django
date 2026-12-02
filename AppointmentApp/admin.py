from datetime import timedelta
from django.contrib import admin
from django.utils import timezone

from AppointmentApp.models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "date du rdv"
    parameter_name = "filter"

    def lookups(self, request, model_admin):
        return [
            ("today", "Today"),
            ("upcoming", "Upcoming app"),
            ("week", "This week"),
        ]

    def queryset(self, request, queryset):
        today = timezone.now()
        if self.value() == "today":
            return queryset.filter(appointment_date__date=today.date())
        if self.value() == "upcoming":
            return queryset.filter(appointment_date__gt=today)
        if self.value() == "week":
            start = today.date() - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))
        return queryset


# Register your models here.
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    list_display = ("reason", "status", "appointment_date", "doctor", "patient")
    # Examples of all predefined Django admin ListFilter classes + custom SimpleListFilter:
    list_filter = (
        DateAppointmentFilter,                                  # Custom SimpleListFilter
        ("status", admin.ChoicesFieldListFilter),               # Predefined: fields with choices
        ("appointment_date", admin.DateFieldListFilter),        # Predefined: DateField / DateTimeField
        ("doctor", admin.RelatedFieldListFilter),               # Predefined: ForeignKey / M2M (all objects)
        ("patient", admin.RelatedOnlyFieldListFilter),          # Predefined: ForeignKey / M2M (only used objects)
        ("reason", admin.AllValuesFieldListFilter),             # Predefined: distinct values of any field
        ("prescription", admin.EmptyFieldListFilter),           # Predefined: empty vs non-empty values
        ("doctor__is_active", admin.BooleanFieldListFilter),    # Predefined: BooleanField / NullBooleanField
    )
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
