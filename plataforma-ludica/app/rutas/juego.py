"""Rutas API para jugar actividades y registrar resultados."""

from fastapi import APIRouter, HTTPException, status

from app.esquemas.juego import (
    ActividadJuego,
    IntentoEntrada,
    IntentoRespuesta,
    RespuestaPregunta,
    RespuestaPreguntaEntrada,
)
from app.rutas.dependencias import NinoActualDep, SesionDep
from app.servicios import juego as servicio_juego
from app.servicios import mecanica as servicio_mecanica

router = APIRouter(tags=["Juego"])


@router.get("/api/progreso")
def obtener_progreso(
    sesion: SesionDep,
    nino: NinoActualDep,
) -> dict:
    return servicio_mecanica.progreso(sesion, nino.id)


@router.get(
    "/api/actividades/{actividad_id}/jugar",
    response_model=ActividadJuego,
)
def obtener_actividad_para_jugar(
    actividad_id: int,
    sesion: SesionDep,
    _nino: NinoActualDep,
) -> ActividadJuego:
    actividad = servicio_juego.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    return actividad


@router.post(
    "/api/actividades/{actividad_id}/respuestas",
    response_model=RespuestaPregunta,
)
def responder_pregunta(
    actividad_id: int,
    datos: RespuestaPreguntaEntrada,
    sesion: SesionDep,
    _nino: NinoActualDep,
) -> RespuestaPregunta:
    try:
        respuesta = servicio_juego.revisar_respuesta(
            sesion,
            actividad_id,
            datos.pregunta_id,
            datos.respuesta,
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        ) from error

    if respuesta is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pregunta no encontrada en esta actividad",
        )
    return respuesta


@router.post(
    "/api/intentos",
    response_model=IntentoRespuesta,
    status_code=status.HTTP_201_CREATED,
)
def crear_intento(
    datos: IntentoEntrada,
    sesion: SesionDep,
    nino: NinoActualDep,
) -> IntentoRespuesta:
    intento = servicio_juego.registrar_intento(sesion, nino, datos)
    if intento is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )
    servicio_mecanica.al_registrar_intento(sesion, nino.id)
    return intento
