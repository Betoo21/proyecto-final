from django.urls import path
from empleos.views import *

urlpatterns = [
    path("ver_empleo/<int:id>/",ver_empleo,name="ver_empleo"),
    path("aplicar_trabajo/<int:id>/",aplicar_trabajo,name="aplicar_trabajo"),
    path("postulacion_exitosa/",postulacion_exitosa,name="postulacion_exitosa"),
    path("publicar_oferta/",publicar_oferta,name="publicar_oferta"),
    ]

