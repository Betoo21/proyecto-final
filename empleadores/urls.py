from django.urls import path
from empleadores.views import *

urlpatterns = [
    path("", home, name="home"),
    path("empleadores/", mostrar_empleadores, name="listar_empleadores"),
    path("ver_empleadores/<str:code>", ver_empleadores, name="ver_empleadores"),
    path("sobre_nosotros/",sobre_nosotros, name="sobre_nosotros"),
    path("contacto/",contacto,name="contacto"),
    path("editar_empleador/<str:code>/",editar_empleador,name="editar_empleador"),
    path("eliminar_empleador/<str:code>/",eliminar_empleador,name="eliminar_empleador"),
    path("login/",LoginUsuario.as_view(),name="login"),
    path("logout/",logout_usuario,name="logout"),
    path("registro/",registro_usuario,name="registro"),
    path("editar_perfil/",editar_perfil,name="editar_perfil"),
    path("agregar_empleador/",agregar_empleador,name="agregar_empleador"),
]

