from django.contrib import admin
from empleadores.models import Empleador
# Register your models here.

@admin.register(Empleador)
class EmpleadorAdmin(admin.ModelAdmin):

    list_display = ("apellido","nombre","empresa","zona","telefono","code",)

    list_display_links = ("apellido","nombre",)

    search_fields = ("apellido","nombre","empresa",)

    list_filter = ("zona","empresa",)

    ordering = ("apellido","nombre",)

    readonly_fields = ("code",)