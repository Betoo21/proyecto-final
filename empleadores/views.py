from django.shortcuts import render, get_object_or_404, redirect
from empleadores.models import Empleador
from empleos.models import OfertaLaboral
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.shortcuts import redirect
from .forms import LoginForm, RegistroForm, EditarPerfilForm, EmpleadorForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

def home(request):
    empleos = OfertaLaboral.objects.all()

    contexto = {
        "empleos": empleos
    }

    return render(
        request,
        "empleadores/index.html",
        contexto
    )

def mostrar_empleadores(request):
    lista_empleadores = Empleador.objects.all()

    contexto = {
        "lista_empleadores": lista_empleadores
    }

    return render(
        request,
        "empleadores/listar_empleadores.html",
        contexto
    )

def ver_empleadores(request, code):
    empleador = get_object_or_404(
        Empleador,
        code=code
    )

    context = {
        "empleador": empleador
    }

    return render(
        request,
        "empleadores/ver_empleadores.html",
        context
    )

def sobre_nosotros(request):
    return render(
        request,
        "empleadores/sobre_nosotros.html"
    )

def contacto(request):
    return render(
        request,
        "empleadores/contacto.html"
    )

def editar_empleador(request, code):

    empleador = get_object_or_404(
        Empleador,
        code=code
    )

    if request.method == "POST":

        empleador.nombre = request.POST.get("nombre")
        empleador.apellido = request.POST.get("apellido")
        empleador.empresa = request.POST.get("empresa")
        empleador.zona = request.POST.get("zona")
        empleador.telefono = request.POST.get("telefono")

        empleador.save()

        return redirect("ver_empleadores", code=empleador.code)

    contexto = {
        "empleador": empleador
    }

    return render(
        request,
        "empleadores/editar_empleador.html",
        contexto
    )

def eliminar_empleador(request, code):

    empleador = get_object_or_404(
        Empleador,
        code=code
    )

    if request.method == "POST":

        empleador.delete()

        return redirect("listar_empleadores")

    contexto = {
        "empleador": empleador
    }

    return render(
        request,
        "empleadores/eliminar_empleador.html",
        contexto
    )

class LoginUsuario(LoginView):

    template_name = "empleadores/login.html"
    authentication_form = LoginForm

    def get_success_url(self):
        return "/"

def logout_usuario(request):

    logout(request)

    return redirect("home")

def registro_usuario(request):

    if request.method == "POST":

        formulario = RegistroForm(request.POST)

        if formulario.is_valid():

            usuario = formulario.save()

            login(request, usuario)

            return redirect("home")

    else:

        formulario = RegistroForm()

    return render(
        request,
        "empleadores/registro.html",
        {
            "form": formulario
        }
    )

@login_required
def editar_perfil(request):

    if request.method == "POST":

        formulario = EditarPerfilForm(
            request.POST,
            instance=request.user
        )

        if formulario.is_valid():

            formulario.save()

            return redirect("home")

    else:

        formulario = EditarPerfilForm(
            instance=request.user
        )

    return render(
        request,
        "empleadores/editar_perfil.html",
        {
            "form": formulario
        }
    )

@login_required
def agregar_empleador(request):

    if request.method == "POST":

        formulario = EmpleadorForm(request.POST)

        if formulario.is_valid():

            formulario.save()

            return redirect("listar_empleadores")

    else:

        formulario = EmpleadorForm()

    return render(
        request,
        "empleadores/agregar_empleador.html",
        {
            "form": formulario
        }
    )