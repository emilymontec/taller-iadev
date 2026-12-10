"""Reglas de persistencia y negocio para el ingreso de niños."""

from enum import Enum

from sqlmodel import Session, select

from app.modelos import Clase, Nino


class Avatar(str, Enum):
    COLIBRI = "colibri"
    TORTUGA = "tortuga"
    DELFIN = "delfin"
    JAGUAR = "jaguar"
    BUHO = "buho"
    RANA = "rana"


def listar_ninos_de_clase(sesion: Session, codigo: str) -> list[Nino] | None:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    return sesion.exec(
        select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    ).all()


def ingresar_nino(
    sesion: Session, codigo: str, nino_id: int, avatar: Avatar
) -> Nino | None:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    nino = sesion.exec(
        select(Nino).where(Nino.id == nino_id, Nino.clase_id == clase.id)
    ).first()
    if nino is None:
        return None

    nino.avatar = avatar.value
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino
