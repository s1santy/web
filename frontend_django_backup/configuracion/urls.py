from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

from .views import inicio
from usuarios.views import registro, perfil

# Se agregan editar_cuento y eliminar_cuento
from cuentos.views import (
    publicar_cuento,
    detalle_cuento,
    editar_cuento,
    eliminar_cuento,
)

urlpatterns = [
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
    # Página principal
    path("", inicio, name="inicio"),
    # Panel de administración
    path("admin/", admin.site.urls),
    # Usuarios
    path("registro/", registro, name="registro"),
    path("perfil/", perfil, name="perfil"),
    # Autenticación
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="usuarios/login.html"),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="inicio"),
        name="logout",
    ),
    # Cuentos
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
    # NUEVO: Editar cuento
    path(
        "cuentos/<int:id>/editar/",
        editar_cuento,
        name="editar_cuento",
    ),
    # NUEVO: Eliminar cuento
    path(
        "cuentos/<int:id>/eliminar/",
        eliminar_cuento,
        name="eliminar_cuento",
    ),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
