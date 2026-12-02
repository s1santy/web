from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import F

from .models import Cuento, Comentario
from .forms import CuentoForm, ComentarioForm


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
    cuento = get_object_or_404(
        Cuento.objects.select_related("autor"),
        pk=pk
    )

    # Aumentar lecturas solo si quien entra NO es el autor
    if not request.user.is_authenticated or request.user != cuento.autor:
        Cuento.objects.filter(pk=pk).update(lecturas=F("lecturas") + 1)
        cuento.refresh_from_db(fields=["lecturas"])

    # Guardar comentario
    if request.method == "POST":
        form = ComentarioForm(request.POST)

        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.cuento = cuento

            if request.user.is_authenticated:
                comentario.autor = request.user
                comentario.nombre = request.user.username
            else:
                comentario.autor = None
                comentario.nombre = request.POST.get("nombre", "Invitado")

            comentario.save()
            return redirect("detalle_cuento", pk=pk)
    else:
        form = ComentarioForm()

    comentarios = cuento.comentarios.select_related("autor").all()

    return render(
        request,
        "cuentos/detalle_cuento.html",
        {
            "cuento": cuento,
            "comentarios": comentarios,
            "form": form,
        },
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


# =========================
# ELIMINAR CUENTO
# =========================

@login_required
def eliminar_cuento(request, id):
    cuento = get_object_or_404(
        Cuento,
        id=id,
        autor=request.user
    )

    if request.method == "POST":
        cuento.delete()
        return redirect("perfil")

    return render(
        request,
        "cuentos/eliminar_cuento.html",
        {
            "cuento": cuento,
        },
    )


# =========================
# EDITAR COMENTARIO
# =========================

@login_required
def editar_comentario(request, comentario_id):
    comentario = get_object_or_404(Comentario, id=comentario_id)

    # Solo el dueño del cuento puede editar comentarios
    if comentario.cuento.autor != request.user:
        return redirect("detalle_cuento", pk=comentario.cuento.id)

    if request.method == "POST":
        comentario.nombre = request.POST.get("nombre", comentario.nombre)
        comentario.contenido = request.POST.get("contenido", comentario.contenido)
        comentario.save()
        return redirect("detalle_cuento", pk=comentario.cuento.id)

    return render(
        request,
        "cuentos/editar_comentario.html",
        {"comentario": comentario},
    )


# =========================
# ELIMINAR COMENTARIO
# =========================

@login_required
def eliminar_comentario(request, comentario_id):
    comentario = get_object_or_404(Comentario, id=comentario_id)

    # Solo el dueño del cuento puede eliminar comentarios
    if comentario.cuento.autor != request.user:
        return redirect("detalle_cuento", pk=comentario.cuento.id)

    cuento_id = comentario.cuento.id

    if request.method == "POST":
        comentario.delete()
        return redirect("detalle_cuento", pk=cuento_id)

    return render(
        request,
        "cuentos/eliminar_comentario.html",
        {"comentario": comentario},
    )