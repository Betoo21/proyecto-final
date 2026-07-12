from django.db import models
import uuid
from empleadores.models import Empleador
# Create your models here.

class OfertaLaboral(models.Model):
    titulo = models.CharField(max_length=100)
    empresa = models.CharField(max_length=100)
    zona = models.CharField(max_length=100)
    descripcion = models.TextField()
    requisitos = models.TextField()
    foto = models.ImageField(
        upload_to="empleos/",
        blank=True,
        null=True
    )

    empleador = models.ForeignKey(
        Empleador,
        on_delete=models.CASCADE
    )

    fecha_publicacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.titulo} - {self.empresa}"

class Postulacion(models.Model):
    nombre = models.CharField(max_length=40)
    apellido = models.CharField(max_length=40)
    email = models.EmailField()
    telefono = models.CharField(
        max_length=20
    )
    cv = models.FileField(
        upload_to="cvs/"
    )
    oferta = models.ForeignKey(
        OfertaLaboral,
        on_delete=models.CASCADE
    )
    fecha_postulacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.apellido}, {self.nombre}"