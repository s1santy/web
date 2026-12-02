from django import forms
from .models import Cuento, Comentario


# =========================
# Formulario para cuentos
# =========================

class CuentoForm(forms.ModelForm):
    class Meta:
        model = Cuento
        fields = [
            "titulo",
            "descripcion",
            "categoria",
            "portada",
            "contenido",
        ]

        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Escribe el título del cuento",
                "autocomplete": "off",
            }),
            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Escribe una breve descripción",
            }),
            "categoria": forms.Select(attrs={
                "class": "form-select",
            }),
            "portada": forms.ClearableFileInput(attrs={
                "class": "form-control",
                "accept": "image/*",
            }),
            "contenido": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 12,
                "placeholder": "Comienza a escribir tu historia...",
            }),
        }


# =========================
# Formulario de comentarios
# =========================

class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ["contenido"]

        widgets = {
            "contenido": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Escribe tu comentario...",
            }),
        }