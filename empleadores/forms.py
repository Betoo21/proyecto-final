from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserChangeForm
from .models import Empleador


class LoginForm(AuthenticationForm):

    username = forms.CharField(
        label="Usuario",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ingrese su usuario"
            }
        )
    )

    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ingrese su contraseña"
            }
        )
    )

class RegistroForm(UserCreationForm):

    email = forms.EmailField()

    class Meta:
        model = User

        fields = (
            "username",
            "email",
            "password1",
            "password2",
        )

class EditarPerfilForm(UserChangeForm):

    class Meta:
        model = User

        fields = (
            "username",
            "email",
        )

class EmpleadorForm(forms.ModelForm):

    class Meta:
        model = Empleador

        fields = [
            "nombre",
            "apellido",
            "empresa",
            "zona",
            "telefono",
            "usuario",
        ]