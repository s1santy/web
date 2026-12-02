// =========================================
// Biblioteca Compartida
// Módulo: Usuarios
// Archivo: static/js/registro.js
// Función: Configura el autocompletado del
// formulario de registro.
// =========================================

const username = document.getElementById("id_username");
const email = document.getElementById("id_email");
const password1 = document.getElementById("id_password1");
const password2 = document.getElementById("id_password2");

if (username) {
    username.setAttribute("autocomplete", "username");
}

if (email) {
    email.setAttribute("autocomplete", "email");
}

if (password1) {
    password1.setAttribute("autocomplete", "new-password");
}

if (password2) {
    password2.setAttribute("autocomplete", "new-password");
}