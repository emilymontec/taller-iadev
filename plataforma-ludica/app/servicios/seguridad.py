"""Funciones de seguridad para las contraseñas del docente."""

import hashlib
import hmac
import os

ITERACIONES = 600_000
LONGITUD_SAL = 16


def generar_hash(contrasena: str) -> str:
    sal = os.urandom(LONGITUD_SAL)
    hash_contrasena = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal,
        ITERACIONES,
    )
    return (
        f"pbkdf2_sha256${ITERACIONES}${sal.hex()}${hash_contrasena.hex()}"
    )


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    try:
        algoritmo, iteraciones_texto, sal_texto, hash_texto = hash_guardado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        iteraciones = int(iteraciones_texto)
        sal = bytes.fromhex(sal_texto)
        hash_esperado = bytes.fromhex(hash_texto)
    except (ValueError, AttributeError):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal,
        iteraciones,
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)
