from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static

from .views import inicio
from usuarios.views import registro, perfil
from cuentos.views import publicar_cuento, detalle_cuento

urlpatterns = [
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
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )