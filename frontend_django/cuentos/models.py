from django.db import models
from django.contrib.auth.models import User


class Cuento(models.Model):

    CATEGORIAS = [
        ("Terror", "Terror"),
        ("Fantasia", "Fantasía"),
        ("Romance", "Romance"),
        ("Infantil", "Infantil"),
        ("Aventura", "Aventura"),
        ("Misterio", "Misterio"),
        ("Ciencia Ficcion", "Ciencia Ficción"),
    ]

    titulo = models.CharField(
        max_length=200
    )

    descripcion = models.TextField(
        max_length=500
    )

    contenido = models.TextField()

    portada = models.ImageField(
        upload_to="portadas/",
        blank=True,
        null=True
    )

    categoria = models.CharField(
        max_length=30,
        choices=CATEGORIAS
    )

    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="cuentos"
    )

    fecha_publicacion = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-fecha_publicacion"]

    def __str__(self):
        return self.titulo