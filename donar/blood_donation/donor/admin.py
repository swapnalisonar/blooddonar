from django.contrib import admin
from .models import Donor


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):

    list_display = ('name', 'blood_group', 'city', 'phone')

    search_fields = ('name', 'blood_group', 'city')

    list_filter = ('blood_group', 'city')