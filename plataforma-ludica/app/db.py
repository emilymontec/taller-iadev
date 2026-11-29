"""Configuración de la base de datos y sesiones de SQLModel."""

import os

from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine

URL_BASE_DATOS = os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")

argumentos_conexion = {}
if URL_BASE_DATOS.startswith("sqlite"):
    argumentos_conexion = {"check_same_thread": False}
    if URL_BASE_DATOS == "sqlite://":
        argumentos_conexion["poolclass"] = StaticPool

motor = create_engine(URL_BASE_DATOS, connect_args=argumentos_conexion)


def crear_tablas() -> None:
    from app import modelos  # noqa: F401

    SQLModel.metadata.create_all(motor)


def obtener_sesion():
    with Session(motor) as sesion:
        yield sesion
