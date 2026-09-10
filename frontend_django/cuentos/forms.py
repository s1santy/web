from django import forms
from .models import Cuento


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
                "placeholder": "Escribe el título del cuento"
            }),

            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
                "placeholder": "Escribe una breve descripción"
            }),

            "categoria": forms.Select(attrs={
                "class": "form-select"
            }),

            "contenido": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 12,
                "placeholder": "Comienza a escribir tu historia..."
            }),

            "portada": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }