 const portada = document.getElementById("id_portada");
        const preview = document.getElementById("preview");
        const contenido = document.getElementById("id_contenido");
        const contador = document.getElementById("contador");

        let urlTemporal = null;

        if (portada && preview) {

            portada.addEventListener("change", function (e) {

                const archivo = e.target.files[0];

                if (urlTemporal) {
                    URL.revokeObjectURL(urlTemporal);
                    urlTemporal = null;
                }

                if (archivo) {
                    urlTemporal = URL.createObjectURL(archivo);
                    preview.src = urlTemporal;
                    preview.style.display = "block";
                } else {
                    preview.removeAttribute("src");
                    preview.style.display = "none";
                }

            });

        }

        if (contenido && contador) {

            function actualizarContador() {

                const texto = contenido.value.trim();

                const palabras = texto === ""
                    ? 0
                    : texto.split(/\s+/).filter(Boolean).length;

                contador.textContent = `Palabras: ${palabras}`;

            }

            actualizarContador();

            contenido.addEventListener("input", actualizarContador);

        }

        window.addEventListener("beforeunload", function () {

            if (urlTemporal) {
                URL.revokeObjectURL(urlTemporal);
            }

        });