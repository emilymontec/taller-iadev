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

## Pantalla de juego
**Objetivo:** Implementar la pantalla de juego, la revisión inmediata de respuestas y el registro de intentos.
**Herramienta y modelo:** Copilot con el modelo MAI Code 2 Flash.
**Prompt:**
```text
## Rol
Actúa como desarrollador web con experiencia en FastAPI, SQLModel, Jinja2 y JavaScript.

## Objetivo
Implementar la pantalla de juego: el niño ve las actividades, responde las preguntas de una actividad, sabe inmediatamente si acertó y registra su intento al terminar.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/paginas.py, app/servicios/actividades.py, app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y tests/aceptacion/test_juego.py. Las pruebas son el contrato: si el código y la prueba no coinciden, se corrige el código.

Contrato:
- Todas las rutas requieren un niño en la sesión: sin él, la API responde 401 y las páginas redirigen con 303 a /entrar.
- GET /api/actividades/{id}/jugar: devuelve 200 con {"id", "titulo", "descripcion", "preguntas": [{"id", "enunciado", "opciones"}]}, sin la respuesta correcta, o 404 si la actividad no existe.
- POST /api/actividades/{id}/respuestas con {"pregunta_id", "respuesta"}: devuelve 200 con {"correcta", "respuesta_correcta"}, o 404 si la pregunta no pertenece a la actividad.
- POST /api/intentos con {"actividad_id", "aciertos", "total", "duracion_segundos"}: guarda el intento del niño de la sesión y responde 201 con {"id", "actividad_id", "aciertos", "total", "porcentaje", "fecha"}. Responde 422 si los datos no son posibles y 404 si la actividad no existe.
- GET /juego: página que saluda al niño, muestra su avatar, lista las actividades y ofrece un botón Salir que envía POST /salir y redirige con 303 a /entrar.
- GET /juego/{id}: página de la actividad que carga app/static/juego.js. El script muestra una pregunta a la vez, envía cada respuesta al servidor y registra el intento al terminar.

## Restricciones
- La revisión de cada respuesta la hace el servidor: juego.js nunca recibe la respuesta correcta antes de que el niño responda.
- La lógica va en app/servicios/juego.py y las rutas API van en app/rutas/juego.py con tags=["Juego"] y nino_actual.
- La fecha del intento se guarda en hora de Colombia, sin zona horaria, con ahora_colombia() en app/servicios/fechas.py usando timezone(timedelta(hours=-5)).
- En el modelo Intento, el campo fecha se declara con sa_column=Column(DateTime).
- Las validaciones del intento se declaran en un esquema Pydantic.
- Las plantillas se llaman app/templates/juego.html y app/templates/jugar.html.
- No modifiques ningún archivo de tests/ ni requirements.txt.

## Formato de salida
Antes de escribir código, muestra el plan completo con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
En la carga inicial propia, «¿Qué región tiene el desierto de La Guajira?» tiene como respuesta correcta «Caribe». POST /api/actividades/1/respuestas con {"pregunta_id": 1, "respuesta": "Pacífica"} responde {"correcta": false, "respuesta_correcta": "Caribe"}.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_juego.py, y ruff check . no reporta errores.
```
**Resultado:** Las 46 pruebas quedaron en verde y Ruff pasó sin errores. El navegador mostró el saludo, las tres actividades separadas, la retroalimentación inmediata y confirmó que GET /api/actividades/1/jugar entrega las preguntas sin respuesta_correcta.

## Misiones e insignias
**Objetivo:** Implementar misiones por niño y otorgar una insignia al completar todas sus actividades.
**Herramienta y modelo:** Copilot con el modelo MAI Code 2 Flash.
**Prompt:**
```text
## Rol
Actúa como desarrollador web con experiencia en FastAPI, SQLModel y Jinja2.

## Objetivo
Implementar misiones e insignias sin afectar el juego existente.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/juego.py, app/servicios/juego.py, app/templates/juego.html y tests/aceptacion/test_mecanica_misiones.py.

Las pruebas son el contrato: si el código y la prueba no coinciden, corrige el código.

Contrato:
- Crear modelos SQLModel para Mision e InsigniaGanada, y relacionar Actividad con una misión mediante mision_id.
- Una actividad queda completa al registrar un intento con al menos 60 % de aciertos.
- Una misión está completa solo cuando todas sus actividades tienen al menos un intento completo.
- Otorgar una insignia una sola vez por niño y misión.
- El progreso de cada insignia pertenece al niño autenticado y no se comparte entre niños.
- GET /api/progreso devuelve las misiones, el número de actividades completadas, el total y si el niño tiene insignia.
- Sin sesión, GET /api/progreso responde 401.
- POST /api/intentos conserva la fecha local de Colombia y otorga la insignia al completarse la misión.
- GET /juego muestra el nombre e historia de la misión, el progreso y el estado de la insignia.
- GET /juego/{id} anuncia una insignia nueva al terminar la actividad, cuando corresponda.

## Restricciones
- Toda la lógica de progreso e insignias va en app/servicios/mecanica.py.
- Las rutas API mantienen el prefijo existente y usan nino_actual.
- Las pruebas de aceptación forman parte del contrato y no se deben modificar.
- La carga inicial puede crear datos sintéticos suficientes para verificar el mecanismo.
- Elimina plataforma.db localmente si cambia el esquema y reinicia el servidor para recrear las tablas.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_mecanica_misiones.py, y ruff check . no reporta errores.
```
**Resultado:** Las 7 pruebas de mecánica quedaron verdes. Las 53 pruebas totales pasan y Ruff no reporta errores. El navegador confirmó `/juego` con «Exploradores de Colombia», progreso `0 de 3`, insignia pendiente y las tres actividades; `/api/progreso` devolvió `completadas: 0`, `total: 3` e `insignia: false` para el niño autenticado.

## Reporte de progreso
**Objetivo:** Implementar el reporte de progreso para el docente por cada niño, con intentos, actividades completadas, tiempo jugado y filtro por alias.
**Herramienta y modelo:** Copilot con el modelo MAI Code 2 Flash.
**Prompt:**
```text
## Rol
Actúa como desarrollador web con experiencia en FastAPI, SQLModel y Jinja2.

## Objetivo
Implementar el reporte de progreso para el docente: por cada niño, cuántos intentos hizo, cuántas actividades distintas completó y cuánto tiempo jugó, con un filtro por alias.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/rutas/dependencias.py, app/rutas/docente.py, app/rutas/paginas.py, app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y tests/aceptacion/test_reporte.py. Las pruebas son el contrato: si el código y la prueba no coinciden, se corrige el código.

Contrato:
- GET /api/reporte devuelve 200 con una fila por niño, ordenada por alias, con nino_id, alias, avatar, intentos, actividades_completadas y tiempo_juego_segundos.
- actividades_completadas cuenta las actividades distintas con al menos un intento del niño.
- tiempo_juego_segundos suma duracion_segundos de todos sus intentos.
- El parámetro opcional alias filtra sin distinguir mayúsculas de minúsculas.
- Responde 401 sin docente en la sesión.
- GET /docente/reporte muestra la tabla, el tiempo en minutos con un decimal, el buscador y el botón Salir.
- Sin docente en la sesión, la página redirige con 303 a /docente/ingreso.

## Restricciones
- La consulta va en app/servicios/reporte.py.
- GET /api/reporte va en app/rutas/docente.py con docente_actual.
- La página usa app/templates/reporte.html, extiende base.html y reutiliza estilos.css.
- No modifiques ningún archivo de tests ni requirements.txt.

## Formato de salida
Antes de escribir código, muestra el plan completo con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Si Colibrí hizo 3 intentos de 60, 40 y 50 segundos en 2 actividades distintas, su fila incluye intentos: 3, actividades_completadas: 2 y tiempo_juego_segundos: 150, y la página muestra 2.5 minutos. GET /api/reporte?alias=tort devuelve solo la fila de Tortuga.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de test_reporte.py, y ruff check . no reporta errores.
```
**Resultado:** Las cinco pruebas de reporte quedaron verdes junto con el resto del proyecto, y Ruff pasó sin errores. En el navegador se verificaron las sesiones separadas del niño y el docente y la tabla `/docente/reporte` con los datos de progreso.
