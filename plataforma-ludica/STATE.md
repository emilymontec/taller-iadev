# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Actualizado: 2026-12-10.

- El MVP de Geografía de Colombia tiene especificación con seis historias y contenido propio para Misiones e Insignias.
- SQLModel incluye las entidades Clase, Nino, Actividad, Pregunta e Intento, con SQLite en desarrollo y sesiones por petición.
- Existe el CRUD completo de actividades en `/api/actividades`, con validaciones Pydantic y operaciones de creación, consulta, actualización y eliminación.
- La carga inicial crea una clase, tres niños ficticios y tres actividades de cinco preguntas cada una, solo si la base no tiene ninguna clase.
- El ingreso del niño lista alias por código de clase, guarda uno de los seis avatares permitidos y mantiene `nino_id` en una sesión Starlette.
- La entrada web convierte el código a mayúsculas, permite elegir alias y avatar, y redirige al juego; los códigos inexistentes muestran un aviso.
- La pantalla del niño muestra sus actividades ordenadas y permite jugar una pregunta a la vez con revisión de respuestas en el servidor.
- Los intentos se registran al finalizar, con duración, porcentaje y fecha local de Colombia.
- Las 46 pruebas del proyecto pasan y Ruff no reporta errores.
- La aplicación está integrada en la rama `actividades`; falta completar el pull request, la fusión en `main`, el despliegue y la etiqueta `taller-8`.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-29 | Las rutas reciben peticiones y llaman al servicio; las consultas SQLModel permanecen en `app/servicios/actividades.py`. | Se conserva la separación de responsabilidades definida en AGENTS.md. |
| 2026-11-29 | La carga inicial es idempotente y depende de que la tabla Clase esté vacía. | Render puede borrar el disco al desplegar y el contenido debe volver a estar disponible sin duplicarse. |
| 2026-11-29 | Las validaciones reciben esquemas Pydantic separados de los modelos de tabla. | FastAPI puede responder 422 antes de ejecutar la lógica de persistencia. |
| 2026-12-10 | La sesión del niño conserva únicamente su id y el avatar se valida contra los seis valores admitidos. | La entrada no requiere correo ni contraseña y la sesión identifica al niño entre solicitudes. |
| 2026-12-10 | La API de juego entrega preguntas sin respuestas correctas y valida las respuestas en el servidor. | El niño recibe retroalimentación inmediata sin poder consultar las respuestas antes de responder. |

## Siguiente paso

Continuar el Taller 9 con las reglas de Misiones e insignias. Completar también la integración pendiente del Taller 8: pull request, CI, fusión en `main`, despliegue en Render y etiqueta `taller-8`.
