from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from cuentos.models import Cuento


# =========================
# Página de inicio
# =========================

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


# =========================
# Perfil del usuario
# =========================

@login_required
def perfil(request):
    # Obtiene el perfil del usuario (si existe)
    perfil = getattr(request.user, "perfil", None)

    # Obtiene únicamente los cuentos del usuario logueado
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