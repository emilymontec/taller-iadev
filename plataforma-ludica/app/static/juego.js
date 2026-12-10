const contenedorJuego = document.getElementById("juego");

if (contenedorJuego) {
  const actividadId = contenedorJuego.dataset.actividadId;
  const progreso = document.getElementById("progreso-preguntas");
  const enunciado = document.getElementById("enunciado-pregunta");
  const opciones = document.getElementById("opciones-pregunta");
  const retroalimentacion = document.getElementById("retroalimentacion");
  const botonSiguiente = document.getElementById("siguiente-pregunta");
  const errorJuego = document.getElementById("error-juego");
  let preguntas = [];
  let indicePregunta = 0;
  let aciertos = 0;
  let inicioPartida = Date.now();
  let insigniasIniciales = null;

  function mostrarError(mensaje) {
    errorJuego.textContent = mensaje;
    contenedorJuego.hidden = true;
  }

  function mostrarPregunta() {
    const pregunta = preguntas[indicePregunta];
    progreso.textContent = `Pregunta ${indicePregunta + 1} de ${preguntas.length}`;
    enunciado.textContent = pregunta.enunciado;
    retroalimentacion.textContent = "";
    botonSiguiente.hidden = true;
    botonSiguiente.textContent =
      indicePregunta === preguntas.length - 1 ? "Terminar actividad" : "Siguiente";
    opciones.replaceChildren();

    for (const opcion of pregunta.opciones) {
      const boton = document.createElement("button");
      boton.className = "boton opcion-pregunta";
      boton.type = "button";
      boton.textContent = opcion;
      boton.addEventListener("click", () => enviarRespuesta(pregunta, opcion));
      opciones.appendChild(boton);
    }
  }

  async function cargarInsigniasIniciales() {
    try {
      const respuesta = await fetch("/api/progreso");
      if (!respuesta.ok) {
        throw new Error("No se pudo consultar tu progreso de misiones.");
      }
      const datos = await respuesta.json();
      insigniasIniciales = new Set(
        datos.misiones
          .filter((mision) => mision.insignia)
          .map((mision) => mision.id),
      );
    } catch (error) {
      errorJuego.textContent = error.message;
    }
  }

  async function enviarRespuesta(pregunta, respuesta) {
    for (const boton of opciones.querySelectorAll("button")) {
      boton.disabled = true;
    }
    try {
      const resultado = await fetch(`/api/actividades/${actividadId}/respuestas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ pregunta_id: pregunta.id, respuesta }),
      });
      if (!resultado.ok) {
        throw new Error("No se pudo revisar la respuesta.");
      }

      const datos = await resultado.json();
      if (datos.correcta) {
        aciertos += 1;
        retroalimentacion.textContent = "¡Correcto!";
        retroalimentacion.className = "retroalimentacion respuesta-correcta";
      } else {
        retroalimentacion.textContent =
          `No exactamente. La respuesta correcta es: ${datos.respuesta_correcta}.`;
        retroalimentacion.className = "retroalimentacion respuesta-incorrecta";
      }
      botonSiguiente.hidden = false;
    } catch (error) {
      mostrarError(error.message);
    }
  }

  async function registrarIntento() {
    const duracionSegundos = Math.floor((Date.now() - inicioPartida) / 1000);
    const respuesta = await fetch("/api/intentos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        actividad_id: Number(actividadId),
        aciertos,
        total: preguntas.length,
        duracion_segundos: duracionSegundos,
      }),
    });
    if (!respuesta.ok) {
      throw new Error("No se pudo guardar tu resultado. Inténtalo de nuevo.");
    }
    const intento = await respuesta.json();
    progreso.textContent = "¡Actividad terminada!";
    enunciado.textContent = `Lograste ${intento.aciertos} de ${intento.total} aciertos`;
    retroalimentacion.textContent = `Tu resultado: ${intento.porcentaje} %.`;
    retroalimentacion.className = "retroalimentacion respuesta-correcta";
    if (insigniasIniciales === null) {
      retroalimentacion.textContent +=
        " No se pudo confirmar si ganaste una insignia; consulta tu progreso en misiones.";
    } else {
      try {
        const respuestaProgreso = await fetch("/api/progreso");
        if (!respuestaProgreso.ok) {
          throw new Error("No se pudo consultar el progreso.");
        }
        const datosProgreso = await respuestaProgreso.json();
        const insigniasNuevas = datosProgreso.misiones.filter(
          (mision) => mision.insignia && !insigniasIniciales.has(mision.id),
        );
        if (insigniasNuevas.length > 0) {
          const nombres = insigniasNuevas.map((mision) => mision.nombre).join(", ");
          retroalimentacion.textContent += ` ¡Ganaste la insignia de ${nombres}!`;
        }
      } catch (error) {
        retroalimentacion.textContent += ` Tu resultado se guardó, pero ${error.message}`;
      }
    }
    opciones.replaceChildren();
    botonSiguiente.hidden = true;
  }

  botonSiguiente.addEventListener("click", async () => {
    if (indicePregunta < preguntas.length - 1) {
      indicePregunta += 1;
      mostrarPregunta();
      return;
    }
    botonSiguiente.disabled = true;
    try {
      await registrarIntento();
    } catch (error) {
      mostrarError(error.message);
    }
  });

  fetch(`/api/actividades/${actividadId}/jugar`)
    .then((respuesta) => {
      if (!respuesta.ok) {
        throw new Error("No se pudieron cargar las preguntas de esta actividad.");
      }
      return respuesta.json();
    })
    .then(async (actividad) => {
      preguntas = actividad.preguntas;
      if (preguntas.length === 0) {
        throw new Error("Esta actividad todavía no tiene preguntas.");
      }
      inicioPartida = Date.now();
      await cargarInsigniasIniciales();
      mostrarPregunta();
    })
    .catch((error) => mostrarError(error.message));
}
