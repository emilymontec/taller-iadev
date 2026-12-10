"""Rutas de la API para el ingreso y la sesión de los niños."""

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel, ConfigDict

from app.modelos import Nino
from app.rutas.dependencias import NinoActualDep, SesionDep
from app.servicios import ninos as servicio_ninos
from app.servicios.ninos import Avatar

router = APIRouter(tags=["Niños"])


class IngresoNino(BaseModel):
    codigo: str
    nino_id: int
    avatar: Avatar


class NinoRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str
    avatar: str


@router.get(
    "/api/clases/{codigo}/ninos",
    response_model=list[NinoRespuesta],
)
def listar_ninos(
    codigo: str, sesion: SesionDep
) -> list[Nino]:
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Clase no encontrada",
        )
    return ninos


@router.post("/api/ingreso", response_model=NinoRespuesta)
def ingresar_nino(
    datos: IngresoNino,
    request: Request,
    sesion: SesionDep,
) -> Nino:
    nino = servicio_ninos.ingresar_nino(
        sesion, datos.codigo, datos.nino_id, datos.avatar
    )
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Clase o niño no encontrado",
        )

    request.session["nino_id"] = nino.id
    return nino


@router.get("/api/yo", response_model=NinoRespuesta)
def obtener_nino_actual(nino: NinoActualDep) -> Nino:
    return nino


@router.post("/api/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request) -> Response:
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
