"""Reglas de negocio para consultar preguntas y registrar intentos."""

from sqlmodel import Session, select

from app.esquemas.juego import (
    ActividadJuego,
    ActividadResumen,
    IntentoEntrada,
    IntentoRespuesta,
    PreguntaJuego,
    RespuestaPregunta,
)
from app.modelos import Actividad, Intento, Nino, Pregunta
from app.servicios.fechas import ahora_colombia


def listar_actividades(sesion: Session) -> list[ActividadResumen]:
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    return [
        ActividadResumen(
            id=actividad.id,
            titulo=actividad.titulo,
            descripcion=actividad.descripcion,
            orden=actividad.orden,
            mision_id=actividad.mision_id,
        )
        for actividad in actividades
    ]


def obtener_actividad(
    sesion: Session, actividad_id: int
) -> ActividadJuego | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    return ActividadJuego(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[
            PreguntaJuego(
                id=pregunta.id,
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
            )
            for pregunta in preguntas
        ],
    )


def revisar_respuesta(
    sesion: Session,
    actividad_id: int,
    pregunta_id: int,
    respuesta: str,
) -> RespuestaPregunta | None:
    pregunta = sesion.exec(
        select(Pregunta).where(
            Pregunta.id == pregunta_id,
            Pregunta.actividad_id == actividad_id,
        )
    ).first()
    if pregunta is None:
        return None
    if respuesta not in pregunta.opciones:
        raise ValueError("La respuesta debe ser una de las opciones disponibles")

    return RespuestaPregunta(
        correcta=respuesta == pregunta.respuesta_correcta,
        respuesta_correcta=pregunta.respuesta_correcta,
    )


def registrar_intento(
    sesion: Session,
    nino: Nino,
    datos: IntentoEntrada,
) -> IntentoRespuesta | None:
    actividad = sesion.get(Actividad, datos.actividad_id)
    if actividad is None:
        return None

    intento = Intento(
        nino_id=nino.id,
        actividad_id=actividad.id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    return IntentoRespuesta(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=intento.aciertos / intento.total * 100,
        fecha=intento.fecha,
    )
