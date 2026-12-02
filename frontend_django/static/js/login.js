// =========================================
// Biblioteca Compartida
// Módulo: Usuarios login.html
// Archivo: static/js/login.js
// Función: Gestiona el inicio de sesión
// (autocompletado y mostrar/ocultar contraseña)
// =========================================

const passwordField = document.getElementById("id_password");
const usernameField = document.getElementById("id_username");
const toggle = document.getElementById("togglePassword");

if (usernameField) {
    usernameField.setAttribute("autocomplete", "username");
}

if (passwordField) {
    passwordField.setAttribute("autocomplete", "current-password");
}

if (passwordField && toggle) {

    toggle.addEventListener("click", function () {

        const visible = passwordField.type === "password";

        passwordField.type = visible ? "text" : "password";

        this.textContent = visible ? "🙈" : "👁️";

        this.setAttribute("aria-pressed", visible);

    });

}