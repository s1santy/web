from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Ingrese un usuario"
        })

        self.fields["email"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "correo@gmail.com"
        })

        self.fields["password1"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Ingrese una contraseña"
        })

        self.fields["password2"].widget.attrs.update({
            "class": "form-control",
            "placeholder": "Repita la contraseña"
        })