# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Actualizado: 2026-11-29.

- El MVP de Geografía de Colombia tiene especificación con seis historias y contenido propio para Misiones e Insignias.
- SQLModel incluye las entidades Clase, Nino, Actividad, Pregunta e Intento, con SQLite en desarrollo y sesiones por petición.
- Existe el CRUD completo de actividades en `/api/actividades`, con validaciones Pydantic y operaciones de creación, consulta, actualización y eliminación.
- La carga inicial crea una clase, tres niños ficticios y tres actividades de cinco preguntas cada una, solo si la base no tiene ninguna clase.
- Las 21 pruebas del proyecto pasan y Ruff no reporta errores.
- La aplicación está integrada en la rama `actividades`; falta completar el pull request, la fusión en `main`, el despliegue y la etiqueta `taller-8`.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-29 | Las rutas reciben peticiones y llaman al servicio; las consultas SQLModel permanecen en `app/servicios/actividades.py`. | Se conserva la separación de responsabilidades definida en AGENTS.md. |
| 2026-11-29 | La carga inicial es idempotente y depende de que la tabla Clase esté vacía. | Render puede borrar el disco al desplegar y el contenido debe volver a estar disponible sin duplicarse. |
| 2026-11-29 | Las validaciones reciben esquemas Pydantic separados de los modelos de tabla. | FastAPI puede responder 422 antes de ejecutar la lógica de persistencia. |

## Siguiente paso

Completar la integración del Taller 8: crear y revisar el pull request, esperar el CI verde, fusionar en `main`, verificar el despliegue en Render y crear la etiqueta `taller-8`. El Taller 9 continuará con entrada del niño, pantalla de juego y reglas de la mecánica.
