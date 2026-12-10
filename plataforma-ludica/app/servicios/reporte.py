"""Consultas del reporte de progreso para el docente."""

from sqlmodel import Session, select

from app.modelos import Intento, Nino


def consultar_reporte(
    sesion: Session,
    alias: str | None = None,
) -> list[dict]:
    ninos = sesion.exec(select(Nino).order_by(Nino.alias)).all()
    alias_buscado = alias.strip().lower() if alias else None
    filas: list[dict] = []

    for nino in ninos:
        if alias_buscado and alias_buscado not in nino.alias.lower():
            continue

        intentos = sesion.exec(
            select(Intento).where(Intento.nino_id == nino.id)
        ).all()
        filas.append(
            {
                "nino_id": nino.id,
                "alias": nino.alias,
                "avatar": nino.avatar,
                "intentos": len(intentos),
                "actividades_completadas": len(
                    {intento.actividad_id for intento in intentos}
                ),
                "tiempo_juego_segundos": sum(
                    intento.duracion_segundos for intento in intentos
                ),
            }
        )

    filas.sort(key=lambda fila: fila["alias"])
    return filas
