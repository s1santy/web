from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from cuentos import views as cuentos_views

from .views import inicio, categorias, explorar
from usuarios.views import registro, perfil
from cuentos.views import (
    publicar_cuento,
    detalle_cuento,
    editar_cuento,
    eliminar_cuento,
    editar_comentario,
    eliminar_comentario,
)

urlpatterns = [

    # Recuperación de contraseña
    path(
        "password_reset/",
        auth_views.PasswordResetView.as_view(
            template_name="usuarios/recuperar_password.html"
        ),
        name="password_reset",
    ),

    path(
        "password_reset_done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="usuarios/password_reset_done.html"
        ),
        name="password_reset_done",
    ),

    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="usuarios/password_reset_confirm.html"
        ),
        name="password_reset_confirm",
    ),

    path(
        "reset_done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="usuarios/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),

    # ==================================================
    # PRINCIPAL
    # ==================================================

    path("", inicio, name="inicio"),

    path("categorias/", categorias, name="categorias"),

    path("explorar/", explorar, name="explorar"),

    path("admin/", admin.site.urls),

    # ==================================================
    # USUARIOS
    # ==================================================

    path("registro/", registro, name="registro"),

    path("perfil/", perfil, name="perfil"),

    # ==================================================
    # AUTENTICACIÓN
    # ==================================================

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="usuarios/login.html"
        ),
        name="login",
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="inicio"),
        name="logout",
    ),

    # ==================================================
    # CUENTOS
    # ==================================================

    path(
        "cuentos/publicar/",
        publicar_cuento,
        name="publicar_cuento",
    ),

    path(
        "cuentos/<int:pk>/",
        detalle_cuento,
        name="detalle_cuento",
    ),

    path(
        "cuentos/<int:id>/editar/",
        editar_cuento,
        name="editar_cuento",
    ),

    path(
        "cuentos/<int:id>/eliminar/",
        eliminar_cuento,
        name="eliminar_cuento",
    ),

    # ==================================================
    # COMENTARIOS
    # ==================================================

    path(
        "comentario/<int:comentario_id>/editar/",
        editar_comentario,
        name="editar_comentario",
    ),

    path(
        "comentario/<int:comentario_id>/eliminar/",
        eliminar_comentario,
        name="eliminar_comentario",
    ),
]


# ======================================================
# ARCHIVOS MEDIA
# ======================================================

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )