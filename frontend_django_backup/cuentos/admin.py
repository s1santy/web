from django.contrib import admin
from .models import Cuento


@admin.register(Cuento)
class CuentoAdmin(admin.ModelAdmin):

    list_display = (
        "titulo",
        "autor",
        "categoria",
        "fecha_publicacion",
    )

    list_filter = (
        "categoria",
        "fecha_publicacion",
    )

    search_fields = (
        "titulo",
        "autor__username",
    )