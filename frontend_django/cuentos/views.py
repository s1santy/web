from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Cuento
from .forms import CuentoForm


# =========================
# PERFIL DEL USUARIO
# =========================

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
        },
    )


# =========================
# PUBLICAR CUENTO
# =========================

@login_required
def publicar_cuento(request):
    if request.method == "POST":
        formulario = CuentoForm(request.POST, request.FILES)

        if formulario.is_valid():
            cuento = formulario.save(commit=False)
            cuento.autor = request.user
            cuento.save()
            return redirect("inicio")

    else:
        formulario = CuentoForm()

    return render(
        request,
        "cuentos/publicar_cuento.html",
        {"formulario": formulario},
    )


# =========================
# DETALLE DEL CUENTO
# =========================

def detalle_cuento(request, pk):
    cuento = get_object_or_404(Cuento, pk=pk)

    return render(
        request,
        "cuentos/detalle.html",
        {"cuento": cuento},
    )

# =========================
# EDITAR CUENTO
# =========================

@login_required
def editar_cuento(request, id):
    cuento = get_object_or_404(
        Cuento,
        id=id,
        autor=request.user
    )

    if request.method == "POST":
        formulario = CuentoForm(
            request.POST,
            request.FILES,
            instance=cuento
        )

        if formulario.is_valid():
            formulario.save()
            return redirect("perfil")

    else:
        formulario = CuentoForm(instance=cuento)

    return render(
        request,
        "cuentos/editar_cuento.html",
        {
            "formulario": formulario,
            "cuento": cuento,
        },
    )