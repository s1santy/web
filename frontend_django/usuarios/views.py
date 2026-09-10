from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import RegistroForm
from .models import Perfil
from cuentos.models import Cuento


def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()

            # Crear automáticamente el perfil del usuario
            Perfil.objects.get_or_create(usuario=usuario)

            # Iniciar sesión automáticamente
            login(request, usuario)

            return redirect("perfil")
    else:
        form = RegistroForm()

    return render(
        request,
        "usuarios/registro.html",
        {"form": form},
    )


@login_required
def perfil(request):

    # Crear el perfil si aún no existe
    perfil, creado = Perfil.objects.get_or_create(usuario=request.user)

    # Guardar la foto
    if request.method == "POST" and request.FILES.get("foto"):
        perfil.foto = request.FILES["foto"]
        perfil.save()
        return redirect("perfil")

    # Obtener únicamente los cuentos del usuario
    cuentos_usuario = (
        Cuento.objects
        .filter(autor=request.user)
        .order_by("-fecha_publicacion")
    )

    return render(
        request,
        "usuarios/perfil.html",
        {
            "usuario": request.user,
            "perfil": perfil,
            "cuentos": cuentos_usuario,
            "total_cuentos": cuentos_usuario.count(),
        },
    )