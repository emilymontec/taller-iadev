# Especificación del MVP

## H1. El docente gestiona las actividades del curso

Como docente, quiero crear, consultar, actualizar y eliminar actividades del curso, para organizar el contenido que resuelven los niños.

- Dado que el docente consulta las actividades, cuando solicita la lista, entonces recibe las actividades ordenadas por su campo orden.
- Dado que el docente registra una actividad válida, cuando envía un título y al menos 5 preguntas con 3 o 4 opciones cada una, entonces se crea la actividad.
- Dado que el docente actualiza una actividad existente, cuando reemplaza sus datos y preguntas, entonces conserva el mismo id y muestra el contenido actualizado.
- Dado que el docente elimina una actividad existente, cuando confirma la eliminación, entonces se elimina la actividad y sus preguntas.
- Dado que una actividad no existe, cuando el docente intenta consultarla, actualizarla o eliminarla, entonces la plataforma responde que no fue encontrada.
- Dado que el docente intenta guardar una actividad con título vacío, menos de 5 preguntas o una respuesta correcta fuera de las opciones, cuando envía los datos, entonces la plataforma rechaza el registro con un error de validación.

## H2. La plataforma inicia con contenido del curso

Como niño, quiero encontrar contenido listo al ingresar, para comenzar a aprender sin esperar a que el docente configure actividades.

- Dado una base de datos sin clases, cuando inicia la aplicación, entonces carga una clase de ejemplo, 3 actividades de 5 preguntas y 3 niños ficticios.
- Dado una base de datos que ya contiene una clase, cuando reinicia la aplicación, entonces conserva las 3 actividades iniciales sin duplicarlas.
- Dado que se cargan las actividades iniciales, cuando se consulta el curso, entonces todas pertenecen a Geografía de Colombia.

## H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero identificarme con datos sencillos, para entrar a mis actividades sin correo ni contraseña.

- Dado que el niño conoce el código vigente de su clase, cuando escribe el código, elige un alias y selecciona uno de los 6 avatares disponibles, entonces ingresa a la plataforma.
- Dado que el niño selecciona un avatar, cuando completa la entrada, entonces se guarda uno de estos valores: colibri, tortuga, delfin, jaguar, buho o rana.
- Dado que el código o la identificación de un niño no coincide con los datos registrados, cuando intenta entrar, entonces no se inicia ninguna sesión de juego.

## H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero conocer el resultado de cada respuesta, para saber qué aprendí mientras juego.

- Dado que una actividad tiene 5 preguntas, cuando el niño selecciona una opción, entonces la plataforma informa de inmediato si la respuesta es correcta o incorrecta.
- Dado que el niño termina una actividad completa, cuando se registra el intento, entonces se guardan aciertos, total de preguntas y duración en segundos.
- Dado que el niño responde una pregunta, cuando selecciona una opción que no existe entre las opciones registradas, entonces la plataforma rechaza la respuesta.

## H5. La plataforma aplica la regla de Misiones e insignias

Como niño, quiero completar misiones y ganar insignias, para reconocer el progreso de mis actividades.

- Dado que el niño termina una actividad, cuando obtiene el 60 % o más de aciertos, entonces la actividad cuenta como completada.
- Dado que el niño termina una actividad con menos del 60 % de aciertos, cuando se registra el intento, entonces la actividad no cuenta como completada.
- Dado que una misión tiene 3 o más actividades, cuando todas sus actividades están completadas, entonces el niño gana su insignia.
- Dado que el niño ya ganó una insignia, cuando repite o falla otra actividad, entonces conserva la insignia ganada.
- Dado que una misión tiene varias actividades completadas, cuando el niño consulta su progreso, entonces la plataforma muestra el número de actividades completadas sobre el total de actividades de la misión.

## H6. El docente consulta el progreso de cada niño

Como docente, quiero consultar el progreso individual de los niños, para identificar dificultades y acompañar su aprendizaje.

- Dado que el docente selecciona un niño, cuando consulta su progreso, entonces puede ver sus actividades completadas sin repetirlas.
- Dado que el niño ha realizado intentos, cuando el docente consulta sus resultados, entonces puede ver el tiempo total de juego y sus departamentos o capitales confundidos.
- Dado que el docente consulta una misión, cuando varios niños tienen progreso distinto, entonces puede ver cuántas actividades completó cada niño y qué insignias obtuvo.

## Fuera de alcance

- Actividades de arrastrar elementos y tocar un mapa, aunque pueden mencionarse en ejemplos futuros del curso.
- Misiones, insignias y ranking en el MVP actual no incluyen duelos ni partidas en tiempo real.
- Personalización avanzada de misiones, juegos entre niños y cuentas con correo o contraseña.

## Dudas abiertas

| Duda | Supuesto |
|---|---|
| ¿Cuál es la vigencia del código de clase y qué ocurre si está vencido? | El código no vence automáticamente y permanece válido hasta que el docente lo regenere; al regenerarlo, el código anterior deja de aceptar ingresos. |
| ¿Qué ocurre con el progreso si el docente modifica una misión o cambia las regiones elegidas? | Editar una misión conserva el avance de las actividades que permanecen; retirar una región solo oculta sus misiones y no elimina el progreso. |
| ¿Las misiones tienen actividades de un catálogo cerrado o pueden ser creadas por el docente? | El docente agrupa actividades de un catálogo cerrado; en el MVP no crea actividades nuevas. |
| ¿Cómo se agrupan las actividades dentro de una misión? | Las misiones se agrupan por región natural. |
| ¿Las misiones tienen límite de tiempo? | Las misiones no tienen límite de tiempo; el niño las completa a su ritmo. |
| ¿Cómo se expresa la competencia entre niños? | El ranking grupal se calcula con el total de insignias y actividades completadas, sin duelos ni partidas en tiempo real. |
