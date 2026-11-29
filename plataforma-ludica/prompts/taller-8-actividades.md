## Rol
Actua como analista de requisitos de software.

## Objetivo
Redactar en specs/spec.md la especificacion del MVP de la plataforma, con la estructura que ya tiene ese archivo.

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/ficha-mecanica.md, specs/dudas-encargo.md y specs/respuestas-cliente.md. Cuando una respuesta del cliente contradiga un supuesto de dudas-encargo.md, prevalece la respuesta del cliente.

## Restricciones
- Incluye exactamente estas seis historias de usuario:
  H1. El docente gestiona las actividades del curso.
  H2. La plataforma inicia con contenido del curso.
  H3. El niño entra con el codigo de la clase, su alias y un avatar.
  H4. El niño resuelve una actividad y sabe de inmediato si acerto.
  H5. La plataforma aplica la regla de la mecanica.
  H6. El docente consulta el progreso de cada niño.
- Cada historia tiene al menos dos criterios Dado/Cuando/Entonces, con los valores exactos de specs/respuestas-cliente.md.
- Todas las actividades son preguntas con 3 o 4 opciones y una respuesta correcta. Los demas tipos de actividad del encargo van en la seccion Fuera de alcance.
- Las dudas que no responde el cliente van en Dudas abiertas, con el supuesto de dudas-encargo.md.
- No agregues funcionalidades que no estén en los documentos.
- En la tabla de Dudas abiertas, la columna Respuesta del cliente se renombra como Supuesto.
- Modifica solo specs/spec.md.

## Formato de salida
Antes de escribir, muestra la lista de historias con sus criterios resumidos en una linea cada uno y espera mi aprobacion.

## Ejemplo
H5. Como niño, quiero completar misiones y ganar insignias, para reconocer el progreso de mis actividades.
- Dado que el niño termina una actividad, cuando obtiene el 60 % o mas de aciertos, entonces la actividad cuenta como completada.
- Dado que el niño gana una insignia al completar una misión, cuando repite o falla otra actividad, entonces conserva la insignia.

## Criterio de éxito
Las seis historias tienen al menos dos criterios cada una y ningún criterio usa términos vagos como rapido, facil o adecuado.

## Modelo de datos

**Objetivo:** crear el modelo SQLModel, la conexion con la base de datos y el diagrama entidad-relacion.

**Herramienta y modelo:** Copilot.

**Prompt:**

```text
## Rol
Actua como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexion con la base de datos:
1. En app/modelos/__init__.py, los modelos de tabla Clase, Nino, Actividad, Pregunta e Intento.
2. En app/db.py, el motor, crear_tablas() y obtener_sesion().
3. En app/main.py, un ciclo de vida que llame a crear_tablas() al iniciar.
4. En specs/plan.md, el diagrama entidad-relacion en Mermaid.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.

## Restricciones
- Usa exactamente los nombres y campos del contrato.
- Guarda opciones en una columna JSON.
- La URL de base de datos se lee de DATABASE_URL, con sqlite:///./plataforma.db como valor predeterminado.
- No agregues dependencias ni modifiques las pruebas.

## Formato de salida
Antes de escribir codigo, muestra las rutas completas y espera aprobacion.

## Criterio de éxito
python -m pytest -v pasa, ruff check . no reporta errores y python -c "import app.main" termina sin errores.
```

**Resultado:** se crearon las cinco entidades, app/db.py, el lifespan y specs/plan.md con sus relaciones. Se verificaron las pruebas, Ruff y el SQL de CREATE TABLE Pregunta.

## API de actividades

**Objetivo:** implementar las operaciones para crear, listar, consultar, actualizar y eliminar actividades de Geografía de Colombia con sus preguntas.

**Implementación:** se añadieron esquemas Pydantic con validaciones, servicios de persistencia, rutas etiquetadas como `Actividades` y el registro del router en `app/main.py`. La actualización reemplaza las preguntas y la eliminación borra explícitamente sus preguntas.

**Verificación:** `python -m pytest -v` pasó las 19 pruebas y `ruff check .` terminó sin errores.

## Contenido inicial

**Objetivo:** cargar una clase ficticia, 3 niños con avatares y 3 actividades de 5 preguntas de Geografía de Colombia de forma idempotente.

**Herramienta y modelo:** Copilot.

**Prompt:**

```text
## Rol
Actúa como desarrollador backend y diseñador de contenidos educativos para niños de 6 a 10 años.

## Objetivo
Crear app/datos_iniciales.py y cargar el contenido inicial del curso Geografía de Colombia.

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/main.py y tests/aceptacion/test_datos_iniciales.py.

## Restricciones
- Carga una clase con código de 6 caracteres, 3 niños ficticios y 3 actividades de 5 preguntas.
- Usa opciones de 3 o 4 textos y una única respuesta correcta.
- Solo carga datos si la tabla Clase está vacía.
- No modifiques las pruebas.

## Formato de salida
Primero muestra los títulos y las 15 preguntas con opciones y respuestas correctas; espera aprobación.

## Criterio de éxito
python -m pytest -v pasa las pruebas de carga inicial y ruff check . no reporta errores.
```

**Resultado:** se cargaron las actividades Regiones naturales de Colombia, Departamentos y capitales y Comida y cultura. Las 15 preguntas fueron revisadas y las pruebas de carga inicial pasan.
