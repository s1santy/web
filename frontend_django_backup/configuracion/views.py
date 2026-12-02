from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from cuentos.models import Cuento


# ======================================================
# PÁGINA DE INICIO
# Muestra todos los cuentos publicados en la biblioteca.
# ======================================================

def inicio(request):
    cuentos = (
        Cuento.objects
        .select_related("autor")
        .all()
        .order_by("-fecha_publicacion")
    )

    return render(
        request,
        "cuentos/inicio.html",
        {
            "cuentos": cuentos,
        },
    )


# ======================================================
# PERFIL DEL USUARIO
# Muestra únicamente los cuentos del usuario logueado.
# ======================================================

@login_required
def perfil(request):
    # Obtiene el perfil del usuario (si existe)
    perfil = getattr(request.user, "perfil", None)

    # Obtiene únicamente los cuentos creados por el usuario
    cuentos_usuario = (
        Cuento.objects
        .filter(autor=request.user)
        .order_by("-fecha_publicacion")
    )

    return render(
        request,
        "cuentos/perfil.html",
        {
            "perfil": perfil,
            "cuentos": cuentos_usuario,
            "total_cuentos": cuentos_usuario.count(),
            "total_comentarios": 0,
            "total_lecturas": 0,
        },
    )