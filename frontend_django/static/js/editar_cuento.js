        const inputPortada = document.getElementById("id_portada");
        const preview = document.getElementById("preview");
        const previewContainer = document.getElementById("preview-container");

        if (inputPortada) {

            let urlTemporal = null;

            inputPortada.addEventListener("change", function (e) {

                const archivo = e.target.files[0];

                if (urlTemporal) {
                    URL.revokeObjectURL(urlTemporal);
                }

                if (archivo) {

                    urlTemporal = URL.createObjectURL(archivo);

                    preview.src = urlTemporal;
                    previewContainer.style.display = "block";

                } else {

                    preview.removeAttribute("src");
                    previewContainer.style.display = "none";

                }

            });

        }