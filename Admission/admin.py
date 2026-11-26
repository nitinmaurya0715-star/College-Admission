
from django.contrib import admin
from .models import Admission


@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'phone',
        'course',
        'status',
        'submitted_at',
    )

    list_filter = (
        'status',
        'course',
        'gender',
        'submitted_at',
    )

    search_fields = (
        'name',
        'email',
        'phone',
    )

    list_editable = ('status',)
