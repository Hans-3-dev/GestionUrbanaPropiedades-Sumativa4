
from django.contrib import admin
from .models import Propiedad


@admin.register(Propiedad)
class PropiedadAdmin(admin.ModelAdmin):
    list_display = (
        'tipo',
        'direccion',
        'comuna',
        'valor_arriendo',
        'estado',
    )
    list_filter = ('tipo', 'estado', 'comuna')
    search_fields = ('direccion', 'comuna')
