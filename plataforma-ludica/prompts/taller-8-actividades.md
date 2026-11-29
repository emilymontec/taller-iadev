# Taller 8: especificacion, modelo de datos y actividades

Curso: Geografia de Colombia. Mecanica: Misiones e insignias.

## Especificacion

**Objetivo:** redactar `specs/spec.md` con las seis historias del MVP.

**Herramienta y modelo:** Copilot.

**Prompt:**

```text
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
```

**Resultado:** se creó la especificación con las seis historias; se confirmó el umbral de 60 % y la permanencia de las insignias para Misiones e insignias.
