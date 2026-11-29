# Especificación del MVP

## H1. El docente gestiona las actividades del curso

Como docente, quiero crear, consultar, actualizar y eliminar actividades del curso, para organizar las preguntas que resuelven los niños.

- Dado que el docente consulta las actividades, cuando solicita la lista, entonces recibe las actividades ordenadas por su campo `orden`.
- Dado que el docente registra una actividad válida, cuando envía un título y 5 preguntas, entonces cada pregunta tiene de 3 a 4 opciones y una sola respuesta correcta.
- Dado que el docente actualiza una actividad existente, cuando reemplaza sus datos y preguntas, entonces conserva el mismo id y muestra el contenido actualizado.
- Dado que el docente elimina una actividad existente, cuando confirma la eliminación, entonces se elimina la actividad y sus preguntas.
- Dado que una actividad no existe, cuando el docente intenta consultarla, actualizarla o eliminarla, entonces la plataforma responde que la actividad no fue encontrada.
- Dado que el docente intenta guardar una actividad, cuando el título está vacío, tiene menos de 5 preguntas o registra una respuesta correcta fuera de las opciones, entonces la plataforma rechaza el registro con un error de validación.

## H2. La plataforma inicia con contenido del curso

Como niño, quiero encontrar contenido listo al ingresar, para comenzar a aprender sin esperar a que el docente configure actividades.

- Dado una base de datos sin clases, cuando inicia la aplicación, entonces carga una clase de ejemplo, 3 actividades de 5 preguntas cada una y 3 niños ficticios.
- Dado una base de datos que ya contiene una clase, cuando reinicia la aplicación, entonces conserva las 3 actividades iniciales sin duplicarlas.
- Dado que se cargan las actividades iniciales, cuando se consulta el curso, entonces todas las actividades pertenecen a Geografía de Colombia.
- Dado que se carga el contenido inicial, cuando se consulta una actividad inicial, entonces contiene 5 preguntas, cada una con de 3 a 4 opciones y una sola respuesta correcta.

## H3. El niño entra con el código de la clase, su alias y un avatar

Como niño, quiero identificarme con datos sencillos, para entrar a mis actividades sin correo ni contraseña.

- Dado que el niño conoce el código vigente de su clase, cuando escribe el código y elige su alias de la lista de niños de esa clase, entonces puede continuar con su entrada.
- Dado que el niño continúa su entrada, cuando selecciona uno de los 6 avatares, entonces se guarda uno de estos valores: `colibri`, `tortuga`, `delfin`, `jaguar`, `buho` o `rana`.
- Dado que el niño completa el código de la clase, su alias y su avatar, cuando los datos coinciden con los registrados, entonces inicia una sesión de juego.
- Dado que el código o la identificación del niño no coincide con los datos registrados, cuando intenta entrar, entonces no se inicia ninguna sesión de juego.
- Dado que el niño selecciona un avatar que no pertenece a los 6 avatares disponibles, cuando intenta completar la entrada, entonces la plataforma rechaza el avatar.

## H4. El niño resuelve una actividad y sabe de inmediato si acertó

Como niño, quiero conocer el resultado de cada respuesta, para saber qué aprendí mientras juego.

- Dado que una actividad tiene 5 preguntas, cuando el niño selecciona una opción válida, entonces la plataforma informa inmediatamente si la respuesta es correcta o incorrecta.
- Dado que el niño termina una actividad completa de 5 preguntas, cuando se registra el intento, entonces se guardan los aciertos, el total de 5 preguntas, la duración en segundos y la fecha.
- Dado que el niño responde una pregunta, cuando selecciona una opción que no existe entre las opciones registradas, entonces la plataforma rechaza la respuesta.
- Dado que el niño termina una actividad completa, cuando el intento se registra, entonces el porcentaje de aciertos se calcula con los aciertos divididos por 5 y multiplicados por 100.

## H5. La plataforma aplica la regla de Misiones e insignias

Como niño, quiero completar misiones y ganar insignias, para reconocer el progreso de mis actividades.

- Dado que el niño termina una actividad de 5 preguntas, cuando obtiene el 60 % o más de aciertos, entonces la actividad cuenta como completada.
- Dado que el niño termina una actividad de 5 preguntas, cuando obtiene menos del 60 % de aciertos, entonces la actividad no cuenta como completada.
- Dado que una misión tiene 3 o más actividades, cuando todas sus actividades cuentan como completadas, entonces el niño gana una insignia.
- Dado que el niño ya ganó una insignia, cuando repite una actividad o falla otra actividad, entonces conserva la insignia ganada.
- Dado que una misión tiene varias actividades completadas, cuando el niño consulta su progreso, entonces la plataforma muestra el número de actividades completadas sobre el total de actividades de la misión.
- Dado que el niño completa una actividad que ya había completado, cuando registra un nuevo intento, entonces las actividades completadas se cuentan una sola vez en las métricas.

## H6. El docente consulta el progreso de cada niño

Como docente, quiero consultar el progreso individual de los niños, para identificar dificultades y acompañar su aprendizaje.

- Dado que el docente selecciona un niño, cuando consulta su progreso, entonces puede ver las actividades completadas sin repetirlas.
- Dado que el niño ha realizado intentos, cuando el docente consulta sus resultados, entonces puede ver el tiempo total de juego como la suma de la duración en segundos de los intentos.
- Dado que el niño ha realizado intentos, cuando el docente consulta sus resultados, entonces puede ver los departamentos o las capitales que respondió incorrectamente.
- Dado que el docente consulta una misión, cuando varios niños tienen progreso distinto, entonces puede ver cuántas actividades completó cada niño y qué insignias obtuvo.
- Dado que el docente consulta el progreso de cada niño, cuando selecciona una actividad completada varias veces, entonces las actividades completadas se cuentan una sola vez.

## Fuera de alcance

- Actividades que no sean preguntas con de 3 a 4 opciones y una sola respuesta correcta.
- Actividades de arrastrar elementos y tocar un mapa.
- Relacionar elementos mediante otras interfaces que no sean preguntas con opciones.
- Duelos, partidas en tiempo real y ranking avanzado.
- Personalización avanzada de misiones y cuentas con correo o contraseña.

## Dudas abiertas

| Duda | Supuesto |
|---|---|
| ¿Cómo se reconoce al mismo niño en una nueva sesión si solo dispone de código de clase y avatar? | Dentro de cada código de clase el avatar es único; la pareja código de clase + avatar identifica al niño y recupera su progreso. |
| ¿Cuál es la vigencia del código de clase y qué debe ocurrir si un niño lo usa vencido? | El código de clase no vence automáticamente; permanece válido hasta que el docente lo regenere y, al regenerarlo, el anterior deja de aceptar ingresos. |
| ¿El código de clase identifica a un colegio, a un docente o a un grupo de estudiantes? | Cada código de clase identifica un único grupo de un docente; un docente puede tener varios códigos, uno por grupo. |
| ¿"Todas las regiones del país" se refiere a las regiones naturales, a los departamentos o a ambos conjuntos? | El contenido cubre las seis regiones naturales de Colombia y, dentro de cada una, sus departamentos y capitales. |
| ¿El avance de la barra se conserva entre sesiones y entre dispositivos distintos? | El avance por niño y misión se guarda en el servidor y se recupera al ingresar con el mismo código y avatar desde cualquier dispositivo. |
| ¿Qué ocurre con el progreso de los niños si el docente modifica una misión o cambia las regiones elegidas? | Editar una misión conserva el avance de las actividades que permanecen; retirar una región solo oculta sus misiones y no elimina el progreso. |
| ¿Las actividades que el docente agrupa provienen de un catálogo cerrado o puede crearlas él mismo? | El docente arma las misiones con actividades de un catálogo cerrado del curso; en el MVP no crea actividades nuevas. |
| ¿Cómo se deben agrupar las actividades dentro de cada misión: por región, por departamentos o por nivel de dificultad? | Las misiones se agrupan por región natural; cada misión contiene actividades de una sola región. |
| ¿El docente podrá personalizar el nombre y los temas de las misiones o habrá misiones predefinidas? | El docente parte de una plantilla predefinida y puede cambiar el nombre y el tema de la misión que crea; no cambia el catálogo de actividades. |
| ¿Las misiones tendrán un límite de tiempo o se pueden completar a cualquier ritmo? | Las misiones no tienen límite de tiempo; el niño las completa a su ritmo y el tiempo solo se registra para el reporte. |
| ¿Qué evidencia concreta define que un niño "confunde" un departamento o una capital? | Un departamento o capital se marca como confundido cuando el niño lo responde incorrectamente al menos una vez; el reporte muestra el número de errores por ítem. |
| ¿Cómo se expresa la competencia entre niños: puntaje, ranking, duelos o comparación entre grupos? | La competencia se muestra como un ranking del grupo por insignias y actividades completadas; no hay duelos ni partidas en tiempo real. |
| ¿La mecánica individual de insignias es compatible con la competencia entre niños que pide el cliente? | Las insignias son individuales; el ranking grupal se calcula con el total de insignias y actividades completadas de cada niño. |
| ¿Toda actividad debe resolverse sobre el mapa, incluida la de relacionar departamentos con capitales? | Solo las actividades de ubicación usan el mapa; las de relacionar y adivinar usan fichas o texto, y cada misión incluye al menos una actividad sobre el mapa. |
| ¿Cómo puede el docente ver "cuánto le falta para las demás" insignias si él mismo crea las misiones y estas pueden no existir todavía? | El docente ve las insignias obtenidas y el avance de las misiones vigentes de su grupo; no se muestran insignias de misiones que aún no existen. |
| ¿Qué datos del niño ve el docente y durante cuánto tiempo se conservan? | El docente ve el avatar, las actividades completadas, los errores por departamento o capital, el tiempo y las insignias; no ve nombres reales. Los datos se conservan mientras el código de clase esté activo y se eliminan al borrarlo. |
