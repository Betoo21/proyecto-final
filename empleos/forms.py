from django import forms
from .models import OfertaLaboral


class OfertaLaboralForm(forms.ModelForm):

    class Meta:
        model = OfertaLaboral

        fields = [
            "titulo",
            "empresa",
            "zona",
            "descripcion",
            "requisitos",
            "foto",
        ]