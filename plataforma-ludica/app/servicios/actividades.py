"""Reglas de persistencia y negocio para la gestión de actividades."""

from sqlmodel import Session, select

from app.esquemas.actividades import (
    ActividadEntrada,
    ActividadRespuesta,
    PreguntaRespuesta,
)
from app.modelos import Actividad, Pregunta


def _respuesta_actividad(
    sesion: Session, actividad: Actividad
) -> ActividadRespuesta:
    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad.id)
    ).all()
    return ActividadRespuesta(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        orden=actividad.orden,
        preguntas=[
            PreguntaRespuesta(
                id=pregunta.id,
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
            )
            for pregunta in preguntas
        ],
    )


def listar_actividades(sesion: Session) -> list[ActividadRespuesta]:
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden)).all()
    return [_respuesta_actividad(sesion, actividad) for actividad in actividades]


def crear_actividad(
    sesion: Session, datos: ActividadEntrada
) -> ActividadRespuesta:
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.flush()

    preguntas = [
        Pregunta(
            enunciado=pregunta.enunciado,
            opciones=pregunta.opciones,
            respuesta_correcta=pregunta.respuesta_correcta,
            actividad_id=actividad.id,
        )
        for pregunta in datos.preguntas
    ]
    sesion.add_all(preguntas)
    sesion.commit()
    sesion.refresh(actividad)
    return _respuesta_actividad(sesion, actividad)


def obtener_actividad(
    sesion: Session, actividad_id: int
) -> ActividadRespuesta | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    return _respuesta_actividad(sesion, actividad)


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> ActividadRespuesta | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden

    preguntas_actuales = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in preguntas_actuales:
        sesion.delete(pregunta)

    sesion.add_all(
        [
            Pregunta(
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
                respuesta_correcta=pregunta.respuesta_correcta,
                actividad_id=actividad_id,
            )
            for pregunta in datos.preguntas
        ]
    )
    sesion.commit()
    sesion.refresh(actividad)
    return _respuesta_actividad(sesion, actividad)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False

    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in preguntas:
        sesion.delete(pregunta)

    sesion.delete(actividad)
    sesion.commit()
    return True
