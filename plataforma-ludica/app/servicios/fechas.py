"""Funciones para obtener fechas y horas locales del curso."""

from datetime import datetime, timedelta, timezone


def ahora_colombia() -> datetime:
    """Devuelve la hora de Colombia como fecha sin información de zona horaria."""
    return datetime.now(timezone(timedelta(hours=-5))).replace(tzinfo=None)
