from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("registro/", views.registro_view, name="registro"),
    path("recuperar-password/", views.recuperar_password_view, name="recuperar_password"),
    path("logout/", LogoutView.as_view(next_page="login"), name="logout"),
]