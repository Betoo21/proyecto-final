from django.shortcuts import render, get_object_or_404, redirect
from empleos.models import OfertaLaboral, Postulacion
from .forms import OfertaLaboralForm
from django.contrib.auth.decorators import login_required

def ver_empleo(request, id):
    empleo = get_object_or_404(
        OfertaLaboral,
        id=id
    )

    contexto = {
        "empleo": empleo
    }

    return render(request,"empleos/ver_empleo.html",contexto)

def aplicar_trabajo(request, id):

    empleo = get_object_or_404(
        OfertaLaboral,
        id=id
    )

    if request.method == "POST":

        Postulacion.objects.create(
            nombre=request.POST["nombre"],
            apellido=request.POST["apellido"],
            email=request.POST["email"],
            telefono=request.POST["telefono"],
            cv=request.FILES["cv"],
            oferta=empleo
        )

        return redirect("postulacion_exitosa")

    contexto = {
        "empleo": empleo
    }

    return render(
        request,
        "empleos/aplicar_trabajo.html",
        contexto
    )

def postulacion_exitosa(request):
    return render(
        request,
        "empleos/postulacion_exitosa.html"
    )

@login_required
def publicar_oferta(request):

    if request.method == "POST":

        formulario = OfertaLaboralForm(
            request.POST,
            request.FILES
        )

        if formulario.is_valid():

            oferta = formulario.save(commit=False)

            oferta.empleador = request.user.empleador

            oferta.save()

            return redirect("home")
    else:

        formulario = OfertaLaboralForm()

    return render(
        request,
        "empleos/publicar_oferta.html",
        {
            "form": formulario
        }
    )
