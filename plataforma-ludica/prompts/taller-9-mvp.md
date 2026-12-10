# Taller 9: producto mínimo viable
Curso: Geografía de Colombia. Mecánica: Misiones e Insignias.

## Entrada del niño
**Objetivo:** Implementar la entrada del niño con código de clase, alias, avatar y sesión firmada en FastAPI.
**Herramienta y modelo:** Copilot con el modelo MAI Code 2 Flash.
**Prompt:**
```text
## Rol
Actúa como desarrollador web con experiencia en FastAPI, Jinja2 y sesiones de Starlette.

## Objetivo
Implementar la entrada del niño: el niño escribe el código de la clase, elige su alias en la lista de niños de esa clase y selecciona uno de los 6 avatares; la aplicación guarda el avatar y abre una sesión.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/main.py, app/modelos/__init__.py, app/rutas/paginas.py, app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y tests/aceptacion/test_ingreso_nino.py.

Las pruebas son el contrato: si el código y la prueba no coinciden, corrige el código.

Contrato:

- La sesión se maneja con SessionMiddleware de Starlette, registrado en app/main.py con secret_key igual a os.getenv("SECRET_KEY") o, si la variable no existe, una clave temporal generada con secrets.token_urlsafe(32).
- GET /api/clases/{codigo}/ninos: devuelve 200 con [{"id", "alias", "avatar"}] de los niños de la clase, ordenados por id, o 404 si el código no existe.
- POST /api/ingreso con {"codigo", "nino_id", "avatar"}: guarda el avatar del niño, guarda nino_id en request.session y responde 200 con {"id", "alias", "avatar"}. Responde 422 si el avatar no es colibri, tortuga, delfin, jaguar, buho o rana, y 404 si la clase no existe o el niño no pertenece a ella.
- GET /api/yo: devuelve 200 con {"id", "alias", "avatar"} del niño de la sesión, o 401 sin sesión.
- POST /api/salida: devuelve 204 y elimina nino_id de la sesión.
- GET /entrar: muestra un formulario con un campo name="codigo" y dirige a /entrar/{codigo}, convirtiendo el código a mayúsculas.
- GET /entrar/{codigo}: muestra los alias de la clase como opciones y los 6 avatares como imágenes /static/avatares/{avatar}.svg.
- POST /entrar/{codigo}: guarda el avatar, abre la sesión y redirige con 303 a /juego. Si el código no existe, vuelve a mostrar el formulario de /entrar con un aviso.

## Restricciones
- Crea la función nino_actual en app/rutas/dependencias.py. Debe leer la sesión y responder 401 si no hay niño.
- En app/rutas/dependencias.py también define SesionDep = Annotated[Session, Depends(obtener_sesion)], importando obtener_sesion de app.db. Ambas dependencias usan Annotated.
- La lógica va en app/servicios/ninos.py.
- Las rutas API van en app/rutas/ninos.py con tags=["Niños"].
- Las páginas van en app/rutas/paginas.py y las plantillas van en app/templates, extendiendo base.html y usando las clases de app/static/estilos.css.
- Las páginas deben recibir la sesión de base de datos con la misma dependencia de la API.
- Los campos de formulario se reciben con Annotated, por ejemplo Annotated[int, Form()] o Annotated[str, Form()].
- No modifiques ningún archivo de tests/ ni requirements.txt.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Con la clase de la carga inicial, cuyo código es GEO123, POST /api/ingreso con {"codigo": "GEO123", "nino_id": 1, "avatar": "jaguar"} responde 200 con {"id": 1, "alias": "Leon", "avatar": "jaguar"}; después, GET /api/yo responde lo mismo.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_ingreso_nino.py, y ruff check . no reporta errores.

Si después de tres intentos no se cumple, detente y explica el problema sin seguir intentando.
```
**Resultado:** Se completó en el primer intento de implementación. Las 31 pruebas quedaron en verde y Ruff no reportó errores. El navegador confirmó la página de elección con los alias y los seis avatares; la entrada abrió la sesión y mostró el resultado esperado `/juego` como Not Found hasta que se construya en la actividad 2.
