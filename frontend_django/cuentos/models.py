from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinLengthValidator


# =========================
# Modelo de cuentos
# =========================

class Cuento(models.Model):
    CATEGORIAS = [
        ("Terror", "Terror"),
        ("Fantasía", "Fantasía"),
        ("Romance", "Romance"),
        ("Infantil", "Infantil"),
        ("Aventura", "Aventura"),
        ("Misterio", "Misterio"),
        ("Ciencia ficción", "Ciencia ficción"),
    ]

    titulo = models.CharField(max_length=200)

    descripcion = models.TextField(
        max_length=500,
        validators=[MinLengthValidator(10)]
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
        auto_now_add=True,
        db_index=True
    )

    lecturas = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-fecha_publicacion"]
        verbose_name = "Cuento"
        verbose_name_plural = "Cuentos"

    def __str__(self):
        return self.titulo


# =========================
# Modelo de comentarios
# =========================

class Comentario(models.Model):
    cuento = models.ForeignKey(
        Cuento,
        on_delete=models.CASCADE,
        related_name="comentarios"
    )

    # Puede ser nulo cuando comenta un invitado
    autor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="comentarios"
    )

    # Alias del comentario
    nombre = models.CharField(
        max_length=50,
        default="Invitado"
    )

    contenido = models.TextField(
        max_length=500,
        validators=[MinLengthValidator(2)]
    )

    fecha = models.DateTimeField(
        auto_now_add=True,
        db_index=True
    )

    class Meta:
        ordering = ["-fecha"]
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"

    def __str__(self):
        return f"{self.nombre} - {self.cuento.titulo}"