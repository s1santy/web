from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from cuentos.models import Cuento


# ======================================================
# PÁGINA DE INICIO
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
# PÁGINA DE CATEGORÍAS
# ======================================================

def categorias(request):
    cuentos = (
        Cuento.objects
        .select_related("autor")
        .all()
        .order_by("-fecha_publicacion")
    )

    return render(
        request,
        "cuentos/categorias.html",
        {
            "cuentos": cuentos,
        },
    )


# ======================================================
# PÁGINA DE EXPLORAR
# ======================================================

def explorar(request):

    categoria = request.GET.get("categoria")

    cuentos = (
        Cuento.objects
        .select_related("autor")
        .all()
        .order_by("-fecha_publicacion")
    )

    # Filtrar cuentos por categoría
    if categoria and categoria != "Todas":
        cuentos = cuentos.filter(categoria=categoria)

    return render(
        request,
        "cuentos/explorar.html",
        {
            "cuentos": cuentos,
            "categoria_seleccionada": categoria,
        },
    )


# ======================================================
# PERFIL DEL USUARIO
# ======================================================

@login_required
def perfil(request):

    perfil = getattr(request.user, "perfil", None)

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