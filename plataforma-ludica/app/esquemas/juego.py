"""Esquemas de validación y respuesta para las partidas del niño."""

from datetime import datetime
from typing import Self

from pydantic import BaseModel, Field, model_validator


class PreguntaJuego(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuego(BaseModel):
    id: int
    titulo: str
    descripcion: str
    preguntas: list[PreguntaJuego]


class ActividadResumen(BaseModel):
    id: int
    titulo: str
    descripcion: str
    orden: int
    mision_id: int | None


class RespuestaPreguntaEntrada(BaseModel):
    pregunta_id: int = Field(gt=0)
    respuesta: str = Field(min_length=1)


class RespuestaPregunta(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int = Field(gt=0)
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos_no_superan_total(self) -> Self:
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total de preguntas")
        return self


class IntentoRespuesta(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: float
    fecha: datetime
