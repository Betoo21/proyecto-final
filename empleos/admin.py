from django.contrib import admin
from .models import OfertaLaboral, Postulacion


@admin.register(OfertaLaboral)
class OfertaLaboralAdmin(admin.ModelAdmin):

    list_display = (
        "titulo",
        "empresa",
        "zona",
        "empleador",
        "fecha_publicacion"
    )

    search_fields = (
        "titulo",
        "empresa"
    )

    list_filter = (
        "zona",
        "fecha_publicacion"
    )


@admin.register(Postulacion)
class PostulacionAdmin(admin.ModelAdmin):

    list_display = (
        "apellido",
        "nombre",
        "email",
        "oferta",
        "fecha_postulacion"
    )

    search_fields = (
        "apellido",
        "nombre",
        "email"
    )

    list_filter = (
        "oferta",
        "fecha_postulacion"
    )