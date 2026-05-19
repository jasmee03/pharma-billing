from django.contrib import admin
from .models import Medicine

admin.site.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    search_fields = ['med_name', 'med_code']
    ordering = ['med_name']