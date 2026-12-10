"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, Response, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.modelos import Actividad, Nino
from app.rutas.dependencias import SesionDep
from app.servicios import juego as servicio_juego
from app.servicios import mecanica as servicio_mecanica
from app.servicios import ninos as servicio_ninos
from app.servicios.ninos import Avatar

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/entrar", response_class=HTMLResponse)
def formulario_ingreso(request: Request):
    return plantillas.TemplateResponse(request, "entrar.html", {})


@router.post("/entrar")
def dirigir_ingreso(codigo: Annotated[str, Form()]) -> RedirectResponse:
    return RedirectResponse(
        url=f"/entrar/{codigo.strip().upper()}",
        status_code=status.HTTP_303_SEE_OTHER,
    )


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def elegir_nino(
    request: Request, codigo: str, sesion: SesionDep
) -> HTMLResponse:
    codigo = codigo.upper()
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {"aviso": "No encontramos una clase con ese código."},
        )

    return plantillas.TemplateResponse(
        request,
        "elegir_nino.html",
        {
            "codigo": codigo,
            "ninos": ninos,
            "avatares": list(Avatar),
        },
    )


@router.post("/entrar/{codigo}")
def completar_ingreso(
    request: Request,
    codigo: str,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[Avatar, Form()],
    sesion: SesionDep,
) -> Response:
    codigo = codigo.upper()
    ninos = servicio_ninos.listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrar.html",
            {"aviso": "No encontramos una clase con ese código."},
        )

    nino = servicio_ninos.ingresar_nino(sesion, codigo, nino_id, avatar)
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El niño no pertenece a esta clase",
        )

    request.session["nino_id"] = nino.id
    return RedirectResponse("/juego", status_code=status.HTTP_303_SEE_OTHER)


def _nino_de_sesion(request: Request, sesion: SesionDep) -> Nino | None:
    nino_id = request.session.get("nino_id")
    if not isinstance(nino_id, int):
        return None
    return sesion.get(Nino, nino_id)


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep) -> Response:
    nino = _nino_de_sesion(request, sesion)
    if nino is None:
        return RedirectResponse("/entrar", status_code=status.HTTP_303_SEE_OTHER)

    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "actividades": servicio_juego.listar_actividades(sesion),
            "historias_misiones": servicio_mecanica.historias_misiones(sesion),
            "progreso": servicio_mecanica.progreso(sesion, nino.id),
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_jugar(
    request: Request,
    actividad_id: int,
    sesion: SesionDep,
) -> Response:
    nino = _nino_de_sesion(request, sesion)
    if nino is None:
        return RedirectResponse("/entrar", status_code=status.HTTP_303_SEE_OTHER)

    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Actividad no encontrada",
        )

    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {
            "nino": nino,
            "actividad": actividad,
        },
    )


@router.post("/salir")
def salir(request: Request) -> RedirectResponse:
    request.session.pop("nino_id", None)
    return RedirectResponse("/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
