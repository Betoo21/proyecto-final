from django.db import models
import uuid
from django.contrib.auth.models import User

def generar_code():
    return uuid.uuid4().hex

class Empleador(models.Model):

    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="empleador"
    )

    nombre = models.CharField(max_length=20)
    apellido = models.CharField(max_length=20)
    empresa = models.CharField(max_length=50)
    zona = models.CharField(max_length=30)
    code = models.CharField(
        max_length=32,
        unique=True,
        default=generar_code
    )
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.apellido} {self.nombre} - Empresa: {self.empresa}"