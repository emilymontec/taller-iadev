"""Rutas de ingreso y sesión del docente."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.modelos import Docente
from app.rutas.dependencias import DocenteActualDep, SesionDep
from app.servicios.docentes import autenticar
from app.servicios.reporte import consultar_reporte

router = APIRouter(tags=["Docente"])

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")


class DatosIngresoDocente(BaseModel):
    usuario: str
    contrasena: str


class RespuestaIngresoDocente(BaseModel):
    usuario: str


@router.post(
    "/api/docente/ingreso",
    response_model=RespuestaIngresoDocente,
)
def ingresar_docente_api(
    datos: DatosIngresoDocente,
    request: Request,
    sesion: SesionDep,
) -> RespuestaIngresoDocente:
    docente = autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
        )

    request.session["docente_id"] = docente.id
    return RespuestaIngresoDocente(usuario=docente.usuario)


@router.post("/api/docente/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir_docente_api(request: Request) -> Response:
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_ingreso_docente(request: Request) -> HTMLResponse:
    return plantillas.TemplateResponse(
        request,
        "ingreso_docente.html",
        {},
    )


@router.post("/docente/ingreso")
def ingresar_docente_pagina(
    request: Request,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
    sesion: SesionDep,
) -> Response:
    docente = autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "ingreso_docente.html",
            {"aviso": "Usuario o contraseña incorrectos."},
        )

    request.session["docente_id"] = docente.id
    return RedirectResponse(
        "/docente/reporte",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/docente/reporte", response_class=HTMLResponse)
def reporte_docente(
    request: Request,
    sesion: SesionDep,
) -> Response:
    docente_id = request.session.get("docente_id")
    if not isinstance(docente_id, int):
        return RedirectResponse(
            "/docente/ingreso",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    if sesion.get(Docente, docente_id) is None:
        request.session.pop("docente_id", None)
        return RedirectResponse(
            "/docente/ingreso",
            status_code=status.HTTP_303_SEE_OTHER,
        )

    alias = request.query_params.get("alias")
    filas = consultar_reporte(sesion, alias)
    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {"filas": filas, "alias": alias or ""},
    )


@router.post("/docente/salir")
def salir_docente(request: Request) -> RedirectResponse:
    request.session.pop("docente_id", None)
    return RedirectResponse(
        "/docente/ingreso",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/api/reporte")
def reporte_api(
    _docente: DocenteActualDep,
    sesion: SesionDep,
    alias: str | None = None,
) -> list[dict]:
    return consultar_reporte(sesion, alias)
