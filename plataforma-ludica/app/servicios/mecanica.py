"""Reglas de negocio para el progreso de misiones e insignias."""

from sqlmodel import Session, select

from app.modelos import Actividad, InsigniaGanada, Intento, Mision


def progreso_mision(sesion: Session, nino_id: int, mision_id: int) -> tuple[int, int]:
    total = len(
        sesion.exec(
            select(Actividad.id).where(Actividad.mision_id == mision_id)
        ).all()
    )
    if total == 0:
        return 0, 0

    actividades_completadas = sesion.exec(
        select(Intento.actividad_id)
        .join(Actividad, Actividad.id == Intento.actividad_id)
        .where(
            Actividad.mision_id == mision_id,
            Intento.nino_id == nino_id,
            Intento.aciertos * 100 >= Intento.total * 60,
        )
        .distinct()
    ).all()
    return len(actividades_completadas), total


def insignias(sesion: Session, nino_id: int) -> list[int]:
    return list(
        sesion.exec(
            select(InsigniaGanada.mision_id)
            .where(InsigniaGanada.nino_id == nino_id)
            .order_by(InsigniaGanada.mision_id)
        ).all()
    )


def historias_misiones(sesion: Session) -> dict[int, str | None]:
    misiones = sesion.exec(select(Mision)).all()
    return {
        mision.id: mision.historia
        for mision in misiones
        if mision.id is not None
    }


def otorgar_insignias(sesion: Session, nino_id: int) -> list[int]:
    insignias_existentes = set(insignias(sesion, nino_id))
    misiones = sesion.exec(select(Mision).order_by(Mision.id)).all()
    insignias_nuevas: list[int] = []

    for mision in misiones:
        if mision.id is None or mision.id in insignias_existentes:
            continue
        completadas, total = progreso_mision(sesion, nino_id, mision.id)
        if total > 0 and completadas == total:
            sesion.add(InsigniaGanada(nino_id=nino_id, mision_id=mision.id))
            insignias_nuevas.append(mision.id)

    if insignias_nuevas:
        sesion.commit()
    return insignias_nuevas


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    otorgar_insignias(sesion, nino_id)


def progreso(sesion: Session, nino_id: int) -> dict:
    insignias_ganadas = set(insignias(sesion, nino_id))
    misiones = sesion.exec(select(Mision).order_by(Mision.id)).all()
    resultado = []

    for mision in misiones:
        if mision.id is None:
            continue
        completadas, total = progreso_mision(sesion, nino_id, mision.id)
        resultado.append(
            {
                "id": mision.id,
                "nombre": mision.nombre,
                "completadas": completadas,
                "total": total,
                "insignia": mision.id in insignias_ganadas,
            }
        )
    return {"misiones": resultado}
