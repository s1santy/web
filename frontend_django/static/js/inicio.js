document.addEventListener("DOMContentLoaded", () => {

    const botones = document.querySelectorAll(".categoria-btn");
    const cuentos = document.querySelectorAll(".cuento");
    const buscador = document.getElementById("buscador");
    const contador = document.getElementById("contador-resultados");
    const sinResultados = document.getElementById("sin-resultados");
    const seccionCuentos = document.getElementById("ultimos-cuentos");

    let categoriaActual = "todas";

    // Normaliza texto (quita tildes y pasa todo a minúsculas)
    function normalizar(texto) {
        return (texto || "")
            .toLowerCase()
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .trim();
    }

    function filtrar() {

        const texto = buscador ? normalizar(buscador.value) : "";
        let visibles = 0;

        cuentos.forEach((cuento) => {

            const titulo = normalizar(cuento.dataset.titulo);
            const autor = normalizar(cuento.dataset.autor);
            const categoria = normalizar(cuento.dataset.categoria);

            const coincideTexto =
                texto === "" ||
                titulo.includes(texto) ||
                autor.includes(texto) ||
                categoria.includes(texto);

            const coincideCategoria =
                categoriaActual === "todas" ||
                categoria === categoriaActual;

            if (coincideTexto && coincideCategoria) {
                cuento.style.display = "block";
                visibles++;
            } else {
                cuento.style.display = "none";
            }
        });

        // Solo actualiza si existe el contador
        if (contador) {
            contador.textContent = visibles;
        }

        // Solo muestra mensaje si existe el contenedor
        if (sinResultados) {
            if (visibles === 0) {
                sinResultados.style.display = "block";
                sinResultados.innerHTML =
                    categoriaActual === "todas"
                        ? "📚 No hay cuentos disponibles."
                        : `📚 No hay cuentos en la categoría "<strong>${categoriaActual}</strong>".`;
            } else {
                sinResultados.style.display = "none";
            }
        }
    }

    // Eventos de las tarjetas de categorías
    botones.forEach((boton) => {

        boton.addEventListener("click", () => {

            categoriaActual = normalizar(boton.dataset.categoria);

            botones.forEach((b) => b.classList.remove("activa"));
            boton.classList.add("activa");

            filtrar();

            // Baja automáticamente a los cuentos
            if (seccionCuentos) {
                seccionCuentos.scrollIntoView({
                    behavior: "smooth",
                    block: "start"
                });
            }
        });
    });

    // Buscador (si existe)
    if (buscador) {
        buscador.addEventListener("input", filtrar);
    }

    // Estado inicial
    filtrar();
});