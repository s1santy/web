from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),

    path("perfil/", views.perfil, name="perfil"),

    path("cuentos/publicar/", views.publicar_cuento, name="publicar_cuento"),

    path("cuento/<int:id>/", views.detalle_cuento, name="detalle_cuento"),

    path(
        "cuento/<int:id>/editar/",
        views.editar_cuento,
        name="editar_cuento",
    ),

    path(
        "cuento/<int:id>/eliminar/",
        views.eliminar_cuento,
        name="eliminar_cuento",
    ),
]