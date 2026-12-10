"""Carga inicial de datos ficticios del curso."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Mision, Nino, Pregunta
from app.servicios.docentes import crear_docente


def cargar_datos_iniciales(sesion: Session) -> None:
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if contrasena:
        if sesion.exec(select(Docente)).first() is None:
            crear_docente(sesion, "docente", contrasena)

    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Clase muestra", codigo="GEO123")
    sesion.add(clase)
    sesion.flush()

    mision = Mision(
        nombre="Exploradores de Colombia",
        historia="Recorre las regiones, capitales y tradiciones de nuestro país.",
    )
    sesion.add(mision)
    sesion.flush()

    for alias, avatar in (
        ("Leon", "jaguar"),
        ("Tortuga", "tortuga"),
        ("Ave", "colibri"),
    ):
        sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))

    actividades = (
        (
            "Regiones naturales de Colombia",
            "Reconoce las seis regiones naturales y sus características.",
            1,
            (
                (
                    "¿Qué región tiene el desierto de La Guajira?",
                    ["Caribe", "Pacífica", "Andina"],
                    "Caribe",
                ),
                (
                    "¿Dónde se baila el joropo con frecuencia?",
                    ["Orinoquia", "Amazonía", "Pacífica"],
                    "Orinoquia",
                ),
                (
                    "¿Qué región incluye gran parte de la selva amazónica?",
                    ["Amazonía", "Caribe", "Andina"],
                    "Amazonía",
                ),
                (
                    "¿Qué región incluye a Bogotá y Medellín?",
                    ["Andina", "Orinoquia", "Pacífica"],
                    "Andina",
                ),
                (
                    "¿Qué región natural tiene costa sobre el océano Pacífico?",
                    ["Pacífica", "Caribe", "Orinoquia"],
                    "Pacífica",
                ),
            ),
        ),
        (
            "Departamentos y capitales",
            "Relaciona departamentos de Colombia con sus capitales.",
            2,
            (
                ("¿Cuál es la capital de Antioquia?", ["Medellín", "Cali", "Bogotá"], "Medellín"),
                (
                    "¿Cuál es la capital de Bolívar?",
                    ["Cartagena", "Medellín", "Barranquilla"],
                    "Cartagena",
                ),
                (
                    "¿Cuál es la capital de Valle del Cauca?",
                    ["Cali", "Pereira", "Montería"],
                    "Cali",
                ),
                (
                    "¿Cuál es la capital del Atlántico?",
                    ["Barranquilla", "Santa Marta", "Cartagena"],
                    "Barranquilla",
                ),
                ("¿Cuál es la capital de Caldas?", ["Manizales", "Armenia", "Tunja"], "Manizales"),
            ),
        ),
        (
            "Comida y cultura",
            "Explora platos, instrumentos y bailes de las regiones de Colombia.",
            3,
            (
                (
                    "¿Qué plato típico pertenece a la región Andina?",
                    ["Ajiaco", "Mote de queso", "Cazuela de mariscos"],
                    "Ajiaco",
                ),
                (
                    "¿Qué instrumento acompaña tradicionalmente el joropo?",
                    ["Arpa", "Tiple", "Marimba"],
                    "Arpa",
                ),
                (
                    "¿Qué plato es típico de la región Caribe?",
                    ["Mote de queso", "Ajiaco", "Bandeja paisa"],
                    "Mote de queso",
                ),
                (
                    "¿Qué baile representa tradicionalmente la región Caribe?",
                    ["Cumbia", "Joropo", "Bambuco"],
                    "Cumbia",
                ),
                (
                    "¿Qué plato es típico de la región Pacífica?",
                    ["Cazuela de mariscos", "Ajiaco", "Tamales"],
                    "Cazuela de mariscos",
                ),
            ),
        ),
    )

    for titulo, descripcion, orden, preguntas in actividades:
        actividad = Actividad(
            titulo=titulo,
            descripcion=descripcion,
            orden=orden,
            mision_id=mision.id,
        )
        sesion.add(actividad)
        sesion.flush()
        for enunciado, opciones, respuesta in preguntas:
            sesion.add(
                Pregunta(
                    enunciado=enunciado,
                    opciones=list(opciones),
                    respuesta_correcta=respuesta,
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()
