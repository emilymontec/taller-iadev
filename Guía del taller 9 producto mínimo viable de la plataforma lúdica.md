# **Guía del taller 9: producto mínimo viable de la plataforma lúdica** 

## **Qué se hará en este taller y para qué sirve** 

En este taller se completa el producto mínimo viable (MVP) de la plataforma lúdica. Sobre la API de actividades y el contenido inicial del taller 8, se construyen la entrada del niño, la pantalla de juego, la regla de la mecánica, el acceso del docente y el reporte de progreso. Al finalizar, la aplicación publicada en Render permite que un niño entre a su clase, juegue las actividades del curso con la mecánica propia y que el docente consulte su avance. El taller termina con la versión 1.0 del producto. 

Cada actividad entrega una funcionalidad completa: tiene sus pruebas de aceptación, se implementa en su propia rama, se integra a main con un pull request y se publica en Render. Así trabajan los equipos profesionales: el producto crece en incrementos pequeños, y cada incremento queda verificado y desplegado antes de empezar el siguiente. 

|Actividad|Qué se hará|Para qué sirve en el trabajo<br>profesional|
|---|---|---|
|1. Entrada del niño|El niño escribe el código de la<br>clase, elige su alias y su avatar, y<br>la aplicación abre una sesión|La sesión permite que el servidor<br>reconozca a cada usuario en las<br>peticiones siguientes|
|2. Pantalla de juego|El niño responde las preguntas,<br>sabe de inmediato si acertó y se<br>registra su intento|Las decisiones que no deben<br>manipularse, como revisar una<br>respuesta, se toman en el servidor|
|3. Regla de la mecánica|Se implementa la mecánica<br>propia en un módulo aislado y se<br>muestra su estado en el juego|Una regla de negocio aislada se<br>prueba y se modifica sin afectar el<br>resto del sistema|
|4. Acceso del docente|El docente entra con usuario y<br>contraseña, y solo él puede<br>gestionar las actividades|Las contraseñas se guardan como<br>hash y los secretos se leen de<br>variables de entorno|
|5. Reporte de progreso|El docente consulta, por cada<br>niño, los intentos, las actividades<br>completadas y el tiempo de<br>juego|Los datos registrados se<br>convierten en información útil<br>para quien toma decisiones|
|6. Versión 1.0|Se documenta el producto, se<br>hace el recorrido de aceptación<br>en Render y se marca la versión|Una versión se entrega cuando<br>está documentada y verificada por<br>el cliente, no solo cuando el código<br>funciona|



**Idea central:** la especificación y las pruebas establecen qué se construye; el agente propone cómo hacerlo; el desarrollador decide, verifica e integra cada incremento. 

**El ejemplo de la guía.** Como en el taller 8, la guía se desarrolla sobre el proyecto ficticio del curso Música con la mecánica Vidas: el niño inicia cada actividad con 3 vidas, pierde una por cada respuesta incorrecta y la actividad termina cuando se queda sin vidas. Ningún aprendiz tiene la mecánica Vidas. Los prompts, los resultados y las comprobaciones se muestran para ese ejemplo. El trabajo de cada aprendiz consiste en aplicar cada paso a su propio curso y a su propia mecánica, registrados en app/proyecto.py. Los párrafos marcados como **Adaptación** indican qué se debe cambiar. 

## **1. Antes de empezar** 

Este taller es individual y se desarrolla en el repositorio plataforma-ludica. Cada actividad se trabaja en una rama propia, que se integra a main mediante un pull request antes de iniciar la actividad siguiente. 

**Lo que debió quedar listo en el taller 8** 

|Taller|Lo que se usa en este taller|
|---|---|
|Taller 8|specs/spec.md con las seis historias del MVP y specs/respuestas-<br>cliente.md con la mecánica propia; el modelo de datos con las entidades<br>Clase, Nino, Actividad, Pregunta e Intento; la API de actividades con sus<br>pruebas de aceptación en verde; la carga inicial con 3 actividades del curso<br>propio; el pull request fusionado, la etiqueta taller-8 y las actividades<br>visibles en Render|
|Talleres 4 a 7|El repositorio con su entorno virtual, AGENTS.md y STATE.md, los hooks de<br>pre-commit, la plantilla de prompts y el ciclo de prueba primero: se escribe<br>la prueba, se comprueba que falla y se corrige el código hasta que pasa|



**Evidencias durante el trabajo:** antes de la actividad 1 se crea el documento de evidencias, por ejemplo en Word o en Google Docs. Cada paso que produce una evidencia muestra la marca **Evidencia N para el PDF** : la captura se toma y se pega en el documento en ese momento. Si se deja para el final, habrá que repetir los pasos para obtenerla. 

**Evidencia 1 para el PDF:** al inicio del documento de evidencias se escriben la dirección del repositorio plataforma-ludica en GitHub, la dirección de la aplicación en Render, el curso y la mecánica asignados. 

**Registro de prompts durante el trabajo:** al cerrar cada actividad se registra su prompt en el archivo prompts/taller-9-mvp.md, con la estructura que muestra la sección 3. El prompt se copia de la conversación antes de abrir una nueva. 

**Mínimo obligatorio:** el mínimo obligatorio son las actividades 1 a 6. Las actividades de la sección 10 y los pasos marcados como opcionales son extra. 

#### **Requisitos** 

- Visual Studio Code con Copilot, OpenCode y Git, configurados en los talleres anteriores. 

- El repositorio plataforma-ludica en la rama main, con el CI en verde y sin cambios pendientes. Para verificarlo se ejecuta git status: debe responder nothing to commit, working tree clean. 

- El paquete del taller 9, paquete-taller9.zip, descargado de la carpeta del taller 9 del Drive y descomprimido fuera del repositorio, por ejemplo en la carpeta Descargas. Al descomprimirlo 

queda la carpeta paquete-taller9, con las carpetas app, specs y tests y los archivos LEEME.md y prompts-taller-9.md; si Windows crea una carpeta paquete-taller9 dentro de otra con el mismo nombre, se usa la interior. El anexo B describe cada archivo y la actividad en la que se copia. Los archivos se copian al repositorio solo en el paso que lo indica, nunca todos a la vez. 

- Una contraseña inventada para el docente, distinta de cualquier contraseña real, que se usará en la actividad 4. La guía usa musica-docente-2026 como ejemplo; esa contraseña no se usa en el proyecto, porque aparece publicada en esta guía. 

**Dependencia nueva:** la actividad 1 agrega a requirements.txt la biblioteca itsdangerous, que Starlette, la base de FastAPI, necesita para firmar las sesiones. Es la única dependencia nueva del taller y la agrega el desarrollador siguiendo la guía; el agente no agrega dependencias. 

**Términos que se encontrarán en la guía** 

|Término|Significado|
|---|---|
|Sesión|Información que el servidor asocia a un usuario mientras usa<br>la aplicación, por ejemplo qué niño entró|
|Cookie|Dato pequeño que el servidor envía al navegador y que el<br>navegador devuelve en cada petición siguiente|
|Cookie firmada|Cookie acompañada de una firma calculada con una clave<br>secreta; si alguien modifica su contenido, la firma deja de<br>coincidir y el servidor la rechaza|
|Middleware|Componente que procesa todas las peticiones antes de que<br>lleguen a las rutas; SessionMiddleware lee y escribe la cookie<br>de sesión|
|SECRET_KEY|Variable de entorno con la clave secreta que firma las<br>cookies de sesión|
|Autenticación|Comprobación de quién es el usuario, por ejemplo con<br>usuario y contraseña|
|Autorización|Comprobación de lo que un usuario autenticado puede<br>hacer, por ejemplo gestionar actividades|
|Código 401 (Unauthorized)|Respuesta HTTP que indica que la petición requiere un<br>usuario identificado y no lo tiene|
|Hash|Resultado de una función matemática de un solo sentido: a<br>partir de la contraseña se calcula el hash, pero a partir del<br>hash no se puede obtener la contraseña|
|Sal|Valor aleatorio que se combina con cada contraseña antes<br>de calcular el hash, para que dos contraseñas iguales<br>produzcan hashes distintos|



|Término|Significado|
|---|---|
|PBKDF2|Función de derivación de claves que aplica un hash muchas<br>veces seguidas para que adivinar contraseñas por ensayo sea<br>lento; está incluida en la biblioteca estándar de Python|
|Variable de entorno|Valor que se entrega al programa desde el sistema operativo<br>o desde Render, fuera del código; se usa para los secretos|
|Dependencia de FastAPI|Función que FastAPI ejecuta antes de una ruta para<br>entregarle algo que necesita, como la sesión de base de<br>datos o el niño que entró|
|Formulario HTML|Conjunto de campos de una página que el navegador envía<br>al servidor al pulsar un botón|
|Redirección 303 (See Other)|Respuesta que indica al navegador que abra otra dirección;<br>se usa después de procesar un formulario|
|JavaScript|Lenguaje que ejecuta el navegador; en el proyecto controla<br>la pantalla de juego|
|fetch|Función de JavaScript que envía una petición a la API sin<br>recargar la página|
|Fixture|Función de pytest que prepara lo que una prueba necesita,<br>como un cliente con un niño que ya entró|
|Contrato de la mecánica|Documento que fija los nombres de las funciones, los<br>modelos, las respuestas de la API y las pantallas de una<br>mecánica|
|Función de enganche (hook)|Función con un nombre fijo que otra parte del sistema llama<br>en un momento determinado; en el proyecto,<br>al_registrar_intento se llama después de guardar cada<br>intento|
|Ventana privada|Ventana del navegador con sus propias cookies,<br>independientes de las ventanas normales; en Edge se llama<br>InPrivate y en Chrome, incógnito|
|Versión semántica|Numeración de versiones con la forma<br>mayor.menor.corrección, por ejemplo 1.0.0|
|README|Archivo README.md de la raíz del repositorio, que GitHub<br>muestra como portada del proyecto|



**Abreviaturas:** API (interfaz de programación de aplicaciones), CI (integración continua), CSV (valores separados por comas), HTML (lenguaje de marcado de hipertexto), HTTP (protocolo de transferencia de hipertexto), JSON (notación de objetos de JavaScript), MVP (producto mínimo viable), PBKDF2 (función 

de derivación de claves basada en contraseña, versión 2) y SHA-256 (algoritmo de hash seguro de 256 bits). 

#### **Reglas de trabajo** 

- Los archivos de pruebas de aceptación del paquete no se modifican: son el contrato que el código debe cumplir. Cuando el contrato cambia, el paquete entrega la nueva versión del archivo. 

- No se escriben contraseñas reales, claves ni datos personales en ningún prompt, en el código ni en las capturas. La contraseña del docente se entrega a la aplicación solo mediante una variable de entorno. 

- El agente no agrega dependencias. 

- Cada comando que el agente pida ejecutar se lee antes de autorizarlo, y los commits los hace el desarrollador, no el agente. 

- Cada actividad empieza desde main actualizada y termina con su pull request fusionado y su despliegue verificado. 

- Ante una dificultad que no aparezca en la tabla de problemas frecuentes, se copia el mensaje de error completo en el chat de Copilot y se le pide la causa y la solución, sin modificar archivos. 

## **2. Conceptos** 

Antes de las actividades se leen siete ideas que se aplicarán durante el taller. 

### **La sesión y la cookie firmada** 

HTTP no recuerda nada entre una petición y la siguiente: cada petición llega al servidor sin información sobre las anteriores. Para saber qué niño está jugando, la aplicación usa una sesión. Cuando el niño entra, el servidor guarda su id en la sesión y la envía al navegador dentro de una cookie. En cada petición siguiente, el navegador devuelve la cookie y el servidor lee de ella el id del niño. 

En el proyecto, la sesión la maneja SessionMiddleware de Starlette. La cookie va firmada con la clave SECRET_KEY: el niño puede ver la cookie en su navegador, pero si cambia su contenido, por ejemplo para agregar el id del docente y obtener sus permisos, la firma deja de coincidir y el servidor descarta la sesión. En Render, SECRET_KEY ya existe porque render.yaml la genera desde el taller 4. En el equipo local, si la variable no existe, la aplicación usa una clave temporal, y las sesiones se pierden cada vez que el servidor se reinicia. 

### **Autenticación, autorización y el código 401** 

La aplicación tiene dos tipos de usuario. El niño se identifica con el código de la clase y su alias, sin contraseña, porque el encargo pide una entrada sencilla para niños. El docente se identifica con usuario y contraseña, porque gestiona el contenido y consulta los datos de todos los niños. 

Cada ruta protegida recibe una dependencia que comprueba la sesión antes de ejecutarse: nino_actual para las rutas del juego y docente_actual para las del docente. Si la sesión no tiene el usuario requerido, la dependencia responde 401 y la ruta no se ejecuta. Las páginas HTML, en lugar de responder 401, redirigen a la página de entrada correspondiente. 

|Ruta|Quién puede usarla|Sin el usuario<br>requerido|
|---|---|---|
|GET /api/actividades, GET /api/actividades/{id}, GET<br>/api/clases/{codigo}/ninos, POST /api/ingreso y<br>POST /api/docente/ingreso|Cualquiera|No aplica|
|POST, PUT y DELETE de /api/actividades|El docente|401|
|/api/yo, /api/progreso, /api/intentos y las rutas<br>/jugar y /respuestas de cada actividad|El niño que entró|401|
|Páginas /juego|El niño que entró|Redirección 303 a<br>/entrar|
|GET /api/reporte|El docente|401|
|Página /docente/reporte|El docente|Redirección 303 a<br>/docente/ingreso|



### **Las contraseñas se guardan como hash** 

Una contraseña nunca se guarda tal como se escribe. Si la base de datos se filtrara, quedarían expuestas todas las contraseñas, y muchas personas usan la misma en varios servicios. Por eso se guarda su hash: al registrar al docente se calcula el hash de su contraseña y se guarda solo ese resultado; al iniciar sesión se calcula el hash de la contraseña escrita y se compara con el guardado. 

El proyecto usa PBKDF2 con SHA-256, que viene en el módulo hashlib de Python, con 600 000 repeticiones y una sal aleatoria distinta para cada contraseña. La sal hace que dos docentes con la misma contraseña tengan hashes diferentes, y las repeticiones hacen que probar millones de contraseñas sea lento. La comparación final se hace con hmac.compare_digest, que tarda lo mismo sin importar en qué carácter difieren los valores. 

La contraseña del docente tampoco se escribe en el código. Se entrega a la aplicación con la variable de entorno DOCENTE_CONTRASENA: en el equipo local se define en la terminal antes de iniciar el servidor, y en Render se define en la configuración del servicio. Al iniciar, la aplicación crea el docente con esa contraseña si todavía no existe. 

### **Lo que decide el servidor** 

El navegador está en manos del usuario: cualquier persona puede abrir las herramientas de desarrollo y leer o modificar lo que el navegador recibe y envía. Por eso, la API que entrega las preguntas no incluye la respuesta correcta, y la revisión de cada respuesta la hace el servidor. El JavaScript de la pantalla de juego solo muestra preguntas, envía la opción elegida y muestra lo que el servidor responde. Por la misma razón, el servidor valida cada intento antes de guardarlo y responde 422 si los datos no son posibles, por ejemplo más aciertos que preguntas. 

Estas medidas tienen dos límites en el MVP, que se registran en el README. GET /api/actividades sigue mostrando la respuesta correcta, porque el contrato de la historia H1 lo mantiene público para la 

gestión del contenido. Además, el número de aciertos lo envía el navegador al terminar, y el servidor solo comprueba que sea posible. Un producto en producción cerraría ambos límites; en este MVP se aceptan y se documentan. 

Las páginas que reciben formularios siguen el patrón publicar, redirigir y consultar: el formulario se envía con POST, el servidor lo procesa y responde con una redirección 303 a una página que se abre con GET. Así, recargar la página no envía el formulario otra vez. 

### **La mecánica separada del juego** 

El juego, la API y el reporte son iguales para todos los proyectos; lo que cambia es la mecánica. Para que la mecánica no se mezcle con el resto del código, toda su regla va en un solo módulo, app/servicios/mecanica.py. Ese módulo tiene funciones propias de cada mecánica y dos funciones con nombre fijo, que el resto de la aplicación llama sin saber qué mecánica está implementada: 

|Función|Quién la llama|Qué hace|
|---|---|---|
|al_registrar_intento(sesion,<br>nino_id)|POST /api/intentos,<br>después de guardar el<br>intento|Actualiza lo que la mecánica deba<br>guardar; en varias mecánicas no hace<br>nada|
|progreso(sesion, nino_id)|GET /api/progreso y la<br>página /juego|Devuelve el estado de la mecánica para<br>el niño, por ejemplo sus estrellas o su<br>racha|



Las funciones propias de la mecánica reciben datos y devuelven resultados, sin depender de FastAPI. Por eso se pueden probar directamente, como hacen las pruebas de cada mecánica. El contrato de la mecánica, que el paquete entrega para cada una, fija los nombres exactos de esas funciones, los modelos que necesita y lo que muestran las pantallas. 

### **Fechas y hora de Colombia** 

El intento guarda la fecha y la hora en que el niño terminó la actividad. Render ejecuta la aplicación en servidores que usan la hora universal coordinada (UTC), que va 5 horas adelante de Colombia: un intento de las 8 de la noche en Colombia quedaría registrado al día siguiente. Por eso la aplicación calcula la hora de Colombia con timezone(timedelta(hours=-5)) y la guarda sin zona horaria. Colombia no cambia la hora durante el año, de modo que el desfase de 5 horas es fijo. 

Las versiones recientes de SQLModel rechazan las fechas sin zona horaria, salvo que la columna se declare de forma explícita. Por eso, en la actividad 2, el campo fecha de Intento se declara con sa_column=Column(DateTime), de la misma manera que el campo opciones de Pregunta se declaró con una columna JSON en el taller 8. 

### **Cuando el contrato cambia** 

En la actividad 4, el cliente decide que solo el docente puede crear, modificar o eliminar actividades. Esa decisión cambia el contrato de la historia H1: las pruebas de test_actividades.py del taller 8 crean actividades sin ningún usuario, y desde ese momento esa petición debe responder 401. El desarrollador no edita las pruebas para que pasen; el paquete del taller 9 entrega una nueva versión de 

test_actividades.py, en la que las mismas pruebas usan un cliente con el docente autenticado. En un equipo profesional, un cambio de contrato se acuerda con el cliente y llega como una nueva versión de la especificación y de sus pruebas. 

## **3. Procedimiento de integración** 

Las actividades 1 a 6 empiezan y terminan de la misma manera. Esta sección describe ese procedimiento una sola vez; cada actividad indica el nombre de su rama, su mensaje de commit, el título de su pull request y lo que se verifica en Render. En los recuadros de esta sección aparece la rama de la actividad 1, taller-9/entrada; en las demás actividades se escribe el nombre de su rama. 

### **Al iniciar cada actividad: crear la rama** 

Se abre la carpeta plataforma-ludica en Visual Studio Code y una terminal desde Terminal › New Terminal. Se verifica que la línea de la terminal empiece por (.venv); si no, se activa el entorno con .venv\Scripts\activate. Después se actualiza main y se crea la rama de la actividad. 

```
git switch main
git pull
git switch -c taller-9/entrada
```

**Comprobación:** la terminal responde Switched to a new branch con el nombre de la rama, y la barra inferior del editor lo muestra. 

### **Al cerrar cada actividad: integrar y publicar** 

1. En prompts/taller-9-mvp.md se registra la sección de la actividad, con la estructura del recuadro. Cada prompt va dentro de un bloque de código. Si el archivo no existe, se crea con el encabezado del recuadro. 

```
# Taller 9: producto mínimo viable
Curso: [curso]. Mecánica: [mecánica].
```

```
## [Nombre de la actividad, por ejemplo Entrada del niño]
**Objetivo:** [qué debía construir el agente]
**Herramienta y modelo:** Copilot con el modelo [modelo].
**Prompt:** [prompt exacto, dentro de un bloque de código]
**Resultado:** [cuántos intentos necesitó, qué hubo que corregir y qué error del
agente se convirtió en lección]
```

2. Se registran los cambios y se publica la rama. El hook de pre-commit ejecuta Ruff y las pruebas; si alguna falla, el commit no se hace y se corrige el error antes de repetirlo. 

```
git add .
```

```
git commit -m "[Descripción del cambio, por ejemplo Agrega la entrada del niño]"
git push -u origin taller-9/entrada
```

3. En GitHub se abre el pull request con Compare & pull request, con el título que indica la actividad. En la descripción se responden las tres preguntas con la estructura del recuadro, y se selecciona Create pull request. 

```
## Qué cambia
[Funcionalidades nuevas y archivos principales.]
```

```
## Por qué se hizo así
```

```
[Decisiones principales, por ejemplo por qué la revisión de la respuesta la hace el
servidor.]
```

```
## Qué podría romperse
```

```
[Riesgos, por ejemplo una base de datos local creada antes del cambio o una variable
de entorno que falte en Render.]
```

4. Se espera a que el CI termine con el mensaje All checks have passed. Si aparece una X roja, se abre el detalle, se corrige el error en la rama local y se hace commit y push: el pull request se actualiza solo. Con el CI en verde se selecciona Merge pull request y después Confirm merge. 

5. En la terminal se actualiza main local: 

```
git switch main
```

```
git pull
```

6. En Render, en la pestaña Events del servicio, aparece un despliegue nuevo que empieza cuando termina el CI de main. Se espera a que termine con el estado Live y se hace la verificación que indica la actividad, en la dirección pública. Si la aplicación estaba suspendida, la primera visita tarda más en cargar. 

**Comprobación:** en GitHub, en la pestaña Pull requests, sección Closed, el pull request aparece como Merged, y la verificación en Render muestra la funcionalidad nueva. 

En el plan gratuito de Render, el disco se borra con cada despliegue y cada vez que el servicio se reactiva después de estar suspendido por inactividad. En esos casos, la aplicación publicada vuelve a tener solo el contenido inicial: los intentos registrados antes se pierden. Por eso, en las verificaciones que usan intentos, el niño juega y el docente consulta en seguida, sin dejar inactiva la aplicación. Es una limitación conocida del entorno gratuito, y se documenta en el README en la actividad 6. 

## **4. Actividad 1: entrada del niño** 

**Para qué sirve:** la entrada del niño es la puerta de la plataforma. Además de elegir alias y avatar, abre la sesión que el resto del juego usará para saber quién responde y a quién pertenece cada intento. En esta actividad se incorpora el primer componente de seguridad del proyecto: la cookie firmada. 

**Contrato de la entrada del niño** 

|Método y ruta|Qué hace|Respuestas|
|---|---|---|
|GET /api/clases/{codigo}/ninos|Lista los niños de la clase con id, alias y<br>avatar|200, o 404 si el código no<br>existe|
|POST /api/ingreso|Recibe codigo, nino_id y avatar;<br>guarda el avatar y abre la sesión del<br>niño|200 con id, alias y avatar;<br>422 si el avatar no es uno<br>de los 6; 404 si la clase no<br>existe o el niño no<br>pertenece a ella|
|GET /api/yo|Devuelve el niño de la sesión|200, o 401 sin sesión|
|POST /api/salida|Cierra la sesión del niño|204|



|Método y ruta|Qué hace|Respuestas|
|---|---|---|
|GET /entrar|Página con el campo del código de la<br>clase|200|
|GET /entrar/{codigo}|Página para elegir alias y avatar; al<br>enviarla abre la sesión y redirige a<br>/juego|200 y, al enviarla, 303|



### **Paso 1. Crear la rama de trabajo** 

Se crea la rama taller-9/entrada con el procedimiento de la sección 3. 

### **Paso 2. Agregar la dependencia de las sesiones** 

1. Se abre requirements.txt y se agrega al final la línea del recuadro. Se guarda el archivo. 

```
itsdangerous>=2.1,<3.0
```

2. Se instalan las dependencias en el entorno virtual: 

```
pip install -r requirements.txt
```

**Comprobación:** la terminal termina con Successfully installed itsdangerous seguido de su versión. Si responde Requirement already satisfied, la biblioteca ya estaba instalada y se continúa. 

### **Paso 3. Copiar los avatares y las pruebas** 

1. Del paquete del taller 9 se copia la carpeta app/static/avatares, con sus 6 archivos .svg, a la carpeta app/static del repositorio. La ruta final de cada imagen es, por ejemplo, app/static/avatares/jaguar.svg. 

2. Del paquete se copian tests/aceptacion/conftest.py y tests/aceptacion/test_ingreso_nino.py a la carpeta tests/aceptacion del repositorio. Windows pregunta si se reemplaza conftest.py: se elige reemplazar. La nueva versión conserva lo que hacía la del taller 8 y agrega las fixtures clase, cliente_nino y cliente_docente, que preparan una clase de prueba, un niño que ya entró y un docente autenticado. 

3. Los demás archivos de tests del paquete no se copian todavía: cada uno corresponde a una actividad posterior. 

### **Paso 4. Comprobar que fallan** 

```
python -m pytest -v
```

**Comprobación:** las pruebas del taller 8 siguen en verde. De las 10 pruebas de 

tests/aceptacion/test_ingreso_nino.py, 7 aparecen como FAILED, 1 como ERROR y 2 como PASSED: 

- las FAILED muestran, por ejemplo, assert 404 == 200, porque las rutas todavía no existen; 

- la ERROR es test_salida_cierra_la_sesion: falla antes de empezar, porque la fixture cliente_nino no puede abrir la sesión; 

- las 2 PASSED esperan 404 y lo reciben porque la ruta no existe; pasarán por la razón correcta cuando exista. 

**Evidencia 2 para el PDF, parte 1 de 4:** captura del resultado de pytest con las pruebas de test_ingreso_nino.py en rojo. 

### **Paso 5. Pedir la entrada del niño al agente** 

1. Se abre el chat de Copilot con Ctrl+Alt+I, se inicia una conversación nueva con New Chat y se verifican el modo Interactive y los permisos Manual. 

2. Se envía el prompt del recuadro. 

##### <mark>`## Rol`</mark> 

```
Actúa como desarrollador web con experiencia en FastAPI, Jinja2 y sesiones de
Starlette.
```

##### <mark>`## Objetivo`</mark> 

```
Implementar la entrada del niño: el niño escribe el código de la clase, elige su
alias en la lista de niños de esa clase y elige uno de los 6 avatares; la aplicación
guarda el avatar y abre una sesión.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/main.py,
app/modelos/__init__.py, app/rutas/paginas.py, app/templates/base.html,
app/static/estilos.css, tests/aceptacion/conftest.py y
```

```
tests/aceptacion/test_ingreso_nino.py. Las pruebas son el contrato: si el código y la
prueba no coinciden, se corrige el código.
Contrato:
```

```
- La sesión se maneja con SessionMiddleware de Starlette, registrado en app/main.py
con secret_key igual a os.getenv("SECRET_KEY") o, si la variable no existe, una clave
temporal generada con secrets.token_urlsafe(32).
```

```
- GET /api/clases/{codigo}/ninos: 200 con [{"id", "alias", "avatar"}] de los niños de
la clase, ordenados por id, o 404 si el código no existe.
- POST /api/ingreso con {"codigo", "nino_id", "avatar"}: guarda el avatar del niño,
guarda nino_id en request.session y responde 200 con {"id", "alias", "avatar"}.
Responde 422 si el avatar no es colibri, tortuga, delfin, jaguar, buho o rana, y 404
si la clase no existe o el niño no pertenece a ella.
```

```
- GET /api/yo: 200 con {"id", "alias", "avatar"} del niño de la sesión, o 401 sin
sesión.
```

```
- POST /api/salida: 204 y borra nino_id de la sesión.
```

```
- GET /entrar: página con un formulario que pide el código en un campo name="codigo"
y lleva a /entrar/{codigo}, con el código convertido a mayúsculas.
```

```
- GET /entrar/{codigo}: página con los alias de la clase como opciones y los 6
avatares como imágenes /static/avatares/{avatar}.svg. Al enviarla, POST
/entrar/{codigo} guarda el avatar, abre la sesión y redirige con 303 a /juego. Si el
código no existe, se muestra de nuevo el formulario de /entrar con un aviso.
```

##### <mark>`## Restricciones`</mark> 

```
- La función nino_actual, que lee la sesión y responde 401 si no hay niño, va en un
archivo nuevo app/rutas/dependencias.py, junto con la dependencia de la sesión de
base de datos SesionDep = Annotated[Session, Depends(obtener_sesion)], con
obtener_sesion importada de app.db, porque las pruebas reemplazan esa función. Ambas
dependencias se usan con Annotated.
```

```
- La lógica va en app/servicios/ninos.py; las rutas de la API van en
app/rutas/ninos.py con tags=["Niños"]; las páginas van en app/rutas/paginas.py y sus
plantillas en app/templates, extendiendo base.html y usando las clases de
estilos.css.
```

```
- Las páginas obtienen la sesión de base de datos con la misma dependencia de la API,
para que las pruebas usen su base de datos en memoria.
- Los campos de formulario se reciben con Annotated, por ejemplo Annotated[int,
Form()] o Annotated[str, Form()], que es la forma recomendada por FastAPI y evita el
aviso B008 de Ruff.
```

```
- No modifiques ningún archivo de la carpeta tests ni requirements.txt.
```

```
## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y
espera mi aprobación.
```

```
## Ejemplo
Con la clase de la carga inicial, cuyo código es MUS123, POST /api/ingreso con
{"codigo": "MUS123", "nino_id": 1, "avatar": "jaguar"} responde 200 con {"id": 1,
"alias": "Colibrí", "avatar": "jaguar"}, y después GET /api/yo responde lo mismo.
```

```
## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de
tests/aceptacion/test_ingreso_nino.py, y ruff check . no reporta errores. Si después
de 3 intentos no se cumple, detente y explica el problema.
```

**Adaptación:** en la sección Ejemplo se escribe el código de la clase y el alias de un niño de la carga inicial propia, que están en app/datos_iniciales.py. El contrato es el mismo para todos. 

3. Se lee el plan. Debe crear app/rutas/dependencias.py, app/servicios/ninos.py, app/rutas/ninos.py y dos plantillas, por ejemplo app/templates/entrar.html y app/templates/elegir.html, y modificar app/main.py y app/rutas/paginas.py. Puede modificar app/rutas/actividades.py para usar la dependencia de app/rutas/dependencias.py. No debe mencionar ningún archivo de la carpeta tests ni requirements.txt. 

**Evidencia 2 para el PDF, parte 2 de 4:** antes de aprobar, captura del plan con las rutas completas de los archivos. 

4. Cuando el plan sea correcto, se le responde: Aprobado, procede. 

### **Paso 6. Revisar el cambio antes de aceptarlo** 

Mientras trabaja, el agente puede pedir permiso para ejecutar pytest o ruff: se autoriza con Allow Once después de leer el comando. Al terminar, antes de seleccionar Keep, se revisa en el diff: 

- En app/main.py, app.add_middleware(SessionMiddleware, ...) usa os.getenv("SECRET_KEY"). Ninguna clave aparece escrita en el código. 

- En app/rutas/ninos.py, POST /api/ingreso guarda el niño con request.session["nino_id"] = ... y el avatar se valida en el esquema, por ejemplo con Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]: así FastAPI responde 422 sin código adicional. 

- En app/rutas/dependencias.py, nino_actual lanza HTTPException con status_code=401 cuando la sesión no tiene un niño. 

- Las rutas de app/rutas/ninos.py y de las páginas no hacen consultas a la base de datos: llaman a las funciones de app/servicios/ninos.py. 

- Ningún archivo de la carpeta tests aparece entre los cambios, y requirements.txt solo tiene la línea que se agregó en el paso 2. 

Si un archivo no cumple, se selecciona Undo en ese archivo y se le indica al agente qué debe corregir. 

### **Paso 7. Verificar** 

```
python -m pytest -v
ruff check .
```

**Comprobación:** todas las pruebas pasan, incluidas las 10 de tests/aceptacion/test_ingreso_nino.py, y Ruff responde All checks passed! Si alguna prueba falla, se copia el error en el chat y se le pide al agente que lo corrija sin modificar las pruebas. El límite son tres intentos; si después de tres no pasa, se sigue la ruta de salida que aparece a continuación. 

**Ruta de salida si las pruebas no pasan después de tres intentos.** Esta ruta se aplica igual en todas las actividades del taller. 

1. Se registra el problema en STATE.md. 

2. Se abre una conversación nueva con New Chat, se elige otro modelo en el selector de modelos del chat y se envía el mismo prompt, con la salida completa de pytest al final. 

3. Si tampoco pasa, se repite con OpenCode: primero con el agente Plan, para revisar el plan, y después con el agente Build. 

4. Si el problema persiste, se busca el mensaje de error en la tabla de problemas frecuentes de la sección 11 y se le indica al agente la solución que corresponda. 

**Evidencia 2 para el PDF, parte 3 de 4:** captura del resultado de pytest con todas las pruebas en verde y del resultado de ruff check . 

#### **Prueba en el navegador** 

1. Se inicia el servidor: 

```
uvicorn app.main:app --reload
```

2. Se abre http://127.0.0.1:8000/entrar, se escribe el código de la clase propia y se envía el formulario. La página muestra los alias de los tres niños ficticios y los seis avatares. 

3. Se elige un alias y un avatar, y se envía el formulario. El navegador abre /juego y muestra {"detail":"Not Found"}: la página del juego se construye en la actividad 2, y este resultado es el esperado. 

4. Se abre http://127.0.0.1:8000/api/yo. Debe mostrar el alias y el avatar elegidos: el servidor reconoce al niño por la cookie de sesión. 

5. Se detiene el servidor con Ctrl+C. 

**Evidencia 2 para el PDF, parte 4 de 4:** captura de la página de elección de alias y avatar y captura de /api/yo con el niño elegido. 

### **Paso 8. Integrar y publicar** 

Se aplica el procedimiento de la sección 3, con el mensaje de commit Agrega la entrada del niño con sesión y el título de pull request Taller 9: entrada del niño. En prompts/taller-9-mvp.md se registra la sección Entrada del niño. 

**Verificación en Render:** se abre la dirección pública con /entrar al final, por ejemplo https://plataformaludica-abcd.onrender.com/entrar, desde el navegador del celular. Se escribe el código de la clase y se comprueba que aparecen los alias y los avatares. 

## **5. Actividad 2: pantalla de juego** 

**Para qué sirve:** la pantalla de juego es donde el niño usa el producto. En esta actividad se reparte el trabajo entre el navegador y el servidor: el navegador muestra las preguntas y recoge las respuestas; el servidor decide si cada respuesta es correcta y guarda el intento. Esa división evita que la pantalla de juego entregue las respuestas antes de tiempo y que se registren resultados imposibles. 

**Contrato de la pantalla de juego** 

Todas las rutas de este contrato requieren un niño en la sesión: sin él, la API responde 401 y las páginas redirigen con 303 a /entrar. 

|Método y ruta|Qué hace|Respuestas|
|---|---|---|
|GET /api/actividades/{id}/jugar|Entrega la actividad con sus preguntas:<br>id, enunciado y opciones, sin la<br>respuesta correcta|200, o 404 si la actividad<br>no existe|
|POST<br>/api/actividades/{id}/respuestas|Recibe pregunta_id y respuesta; indica<br>si es correcta y cuál era la correcta|200 con correcta y<br>respuesta_correcta, o<br>404 si la pregunta no es<br>de esa actividad|
|POST /api/intentos|Recibe actividad_id, aciertos, total y<br>duracion_segundos; guarda el intento<br>con la fecha de Colombia|201 con el intento y su<br>porcentaje; 422 si los<br>datos no son posibles;<br>404 si la actividad no<br>existe|
|GET /juego|Página con el saludo, el avatar del niño<br>y la lista de actividades|200, o 303 a /entrar|
|GET /juego/{id}|Página de la actividad;<br>app/static/juego.js controla el juego|200, o 303 a /entrar|
|POST /salir|Cierra la sesión del niño|303 a /entrar|



### **Paso 1. Crear la rama de trabajo** 

Se crea la rama taller-9/juego con el procedimiento de la sección 3. 

### **Paso 2. Copiar las pruebas y comprobar que fallan** 

1. Del paquete del taller 9 se copia tests/aceptacion/test_juego.py a la carpeta tests/aceptacion del repositorio. 

2. Se ejecutan las pruebas: 

```
python -m pytest -v
```

**Comprobación:** de las 15 pruebas de tests/aceptacion/test_juego.py, 12 aparecen como FAILED y 3 como PASSED. Las 3 que pasan esperan 404 y lo reciben porque las rutas todavía no existen. Las demás pruebas del proyecto siguen en verde. 

**Evidencia 3 para el PDF, parte 1 de 4:** captura del resultado de pytest con las pruebas de test_juego.py en rojo. 

### **Paso 3. Pedir la pantalla de juego al agente** 

1. En el chat de Copilot se inicia una conversación nueva con New Chat. 

2. Se envía el prompt del recuadro. 

##### <mark>`## Rol`</mark> 

```
Actúa como desarrollador web con experiencia en FastAPI, SQLModel, Jinja2 y
JavaScript.
```

##### <mark>`## Objetivo`</mark> 

```
Implementar la pantalla de juego: el niño ve las actividades, responde las preguntas
de una actividad, sabe de inmediato si acertó y, al terminar, se registra su intento.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/modelos/__init__.py,
app/rutas/dependencias.py, app/rutas/paginas.py, app/servicios/actividades.py,
app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y
tests/aceptacion/test_juego.py. Las pruebas son el contrato: si el código y la prueba
no coinciden, se corrige el código.
Contrato:
```

```
- Todas las rutas de este contrato requieren un niño en la sesión: sin él, la API
responde 401 y las páginas redirigen con 303 a /entrar.
```

```
- GET /api/actividades/{id}/jugar: 200 con {"id", "titulo", "descripcion",
```

```
"preguntas": [{"id", "enunciado", "opciones"}]}, sin la respuesta correcta en ninguna
parte, o 404 si la actividad no existe.
- POST /api/actividades/{id}/respuestas con {"pregunta_id", "respuesta"}: 200 con
{"correcta", "respuesta_correcta"}, o 404 si la pregunta no pertenece a la actividad.
- POST /api/intentos con {"actividad_id", "aciertos", "total", "duracion_segundos"}:
guarda el intento del niño de la sesión y responde 201 con {"id", "actividad_id",
"aciertos", "total", "porcentaje", "fecha"}. Responde 422 si aciertos es negativo o
mayor que total, si total es menor que 1 o si duracion_segundos es negativa, y 404 si
la actividad no existe.
```

```
- GET /juego: página que saluda al niño por su alias, muestra su avatar, lista las
actividades en orden con un enlace a /juego/{id} y tiene un botón Salir que envía
POST /salir, que cierra la sesión y redirige con 303 a /entrar.
```

```
- GET /juego/{id}: página de la actividad que carga app/static/juego.js. El script
pide las preguntas a /jugar, muestra una pregunta a la vez con un botón por opción,
envía cada respuesta a /respuestas, muestra «¡Muy bien!» o la respuesta correcta y,
al terminar, envía el intento con la duración en segundos y muestra los aciertos.
```

##### <mark>`## Restricciones`</mark> 

```
- La revisión de cada respuesta la hace el servidor: juego.js nunca recibe la
respuesta correcta antes de que el niño responda.
```

```
- La lógica va en app/servicios/juego.py y las rutas de la API en app/rutas/juego.py,
con tags=["Juego"] y el niño recibido con la dependencia nino_actual.
- La fecha del intento se guarda en hora de Colombia, sin zona horaria, con una
```

```
función ahora_colombia() de un archivo nuevo app/servicios/fechas.py que usa
timezone(timedelta(hours=-5)). En el modelo Intento, el campo fecha se declara con
sa_column=Column(DateTime), porque las versiones recientes de SQLModel rechazan las
fechas sin zona horaria en una columna declarada de otra forma.
- Las validaciones del intento se declaran en un esquema de Pydantic, para que
FastAPI responda 422.
- Las plantillas de las páginas se llaman app/templates/juego.html y
app/templates/jugar.html.
- No modifiques ningún archivo de la carpeta tests ni requirements.txt.
```

```
## Formato de salida
```

```
Antes de escribir código, muestra el plan con las rutas completas de los archivos y
espera mi aprobación.
```

##### <mark>`## Ejemplo`</mark> 

```
Si la pregunta 2, «¿Qué instrumento se toca soplando?», tiene la respuesta correcta
Flauta, POST /api/actividades/1/respuestas con {"pregunta_id": 2, "respuesta":
"Guitarra"} responde {"correcta": false, "respuesta_correcta": "Flauta"}.
```

```
## Criterio de éxito
```

```
python -m pytest -v pasa todas las pruebas, incluidas las de
tests/aceptacion/test_juego.py, y ruff check . no reporta errores. Si después de 3
intentos no se cumple, detente y explica el problema.
```

**Adaptación:** en la sección Ejemplo se escribe una pregunta de la carga inicial propia, con una respuesta incorrecta y su respuesta correcta. El contrato es el mismo para todos. 

3. Se lee el plan. Debe crear app/servicios/fechas.py, app/servicios/juego.py, app/rutas/juego.py, app/static/juego.js y las plantillas app/templates/juego.html y app/templates/jugar.html, y modificar <mark>`app/modelos/__init__.py`</mark> , app/rutas/paginas.py y app/main.py. No debe mencionar ningún archivo de la carpeta tests. 

**Evidencia 3 para el PDF, parte 2 de 4:** antes de aprobar, captura del plan con las rutas completas de los archivos. 

4. Cuando el plan sea correcto, se le responde: Aprobado, procede. 

### **Paso 4. Revisar el cambio antes de aceptarlo** 

Antes de seleccionar Keep, se revisa en el diff: 

- La función de app/servicios/juego.py que prepara la actividad para jugar arma cada pregunta solo con id, enunciado y opciones. 

- En <mark>`app/modelos/__init__.py`</mark> , el campo fecha de Intento usa sa_column=Column(DateTime), y DateTime se importa de sqlalchemy junto con JSON y Column. 

- El esquema del intento declara las reglas, por ejemplo Field(ge=0) para aciertos, Field(ge=1) para total y una validación que compara aciertos con total. 

- En app/static/juego.js, la decisión de si una respuesta es correcta se toma con el valor correcta que devuelve el servidor, no comparando textos en el navegador. 

- Las rutas de app/rutas/juego.py reciben el niño con la dependencia nino_actual y llaman al servicio. 

Si un archivo no cumple, se selecciona Undo en ese archivo y se le indica al agente qué debe corregir. 

### **Paso 5. Verificar** 

```
python -m pytest -v
ruff check .
```

**Comprobación:** todas las pruebas pasan, incluidas las 15 de tests/aceptacion/test_juego.py, y Ruff responde All checks passed! Si no pasan después de tres intentos, se sigue la ruta de salida de la actividad 1, paso 7. 

**Evidencia 3 para el PDF, parte 3 de 4:** captura del resultado de pytest con todas las pruebas en verde y del resultado de ruff check . 

#### **Prueba en el navegador** 

1. Se inicia el servidor con uvicorn app.main:app --reload, se entra por http://127.0.0.1:8000/entrar con un niño y se comprueba que /juego muestra el saludo, el avatar y las 3 actividades del curso. 

2. Se abre la primera actividad y se responde una pregunta de forma correcta y otra de forma incorrecta. Después de cada respuesta aparece la retroalimentación. Se completa la actividad y aparece el número de aciertos. 

3. Se abre http://127.0.0.1:8000/api/actividades/1/jugar y se busca en la página, con Ctrl+F, el texto respuesta_correcta. No debe aparecer. 

4. Se selecciona Salir en /juego y se comprueba que el navegador vuelve a /entrar. Se detiene el servidor con Ctrl+C. 

**Evidencia 3 para el PDF, parte 4 de 4:** captura de una pregunta con su retroalimentación y captura de /api/actividades/1/jugar, en la que se vean las preguntas sin la respuesta correcta. 

### **Paso 6. Integrar y publicar** 

Se aplica el procedimiento de la sección 3, con la rama taller-9/juego, el mensaje de commit Agrega la pantalla de juego y el registro de intentos y el título de pull request Taller 9: pantalla de juego. En prompts/taller-9-mvp.md se registra la sección Pantalla de juego. 

**Verificación en Render:** desde el celular se entra por /entrar con un niño y se juega una actividad completa en la dirección pública. 

## **6. Actividad 3: regla de la mecánica** 

**Para qué sirve:** la mecánica es lo que distingue a cada proyecto. En esta actividad la regla se implementa en un módulo aislado, con los nombres que fija su contrato, y se conecta con el juego mediante dos funciones de enganche. Es la misma estrategia que usan los equipos profesionales para las reglas de negocio que cambian con frecuencia: el resto del sistema no necesita saber cómo funciona la regla, solo cómo llamarla. 

### **Paso 1. Crear la rama de trabajo** 

Se crea la rama taller-9/mecanica con el procedimiento de la sección 3. 

### **Paso 2. Copiar el contrato de la mecánica** 

1. En el paquete del taller 9 se abre la carpeta specs/contratos-mecanica y se copia a la carpeta specs del repositorio solo el archivo de la mecánica propia, por ejemplo contrato-estrellas.md. 

2. En el repositorio, el archivo copiado se renombra como contrato-mecanica.md. La ruta final es specs/contrato-mecanica.md. 

3. Solo para la mecánica Memoria de parejas: el cliente aclaró la regla del tablero. Del paquete se copia specs/respuestas-cliente/respuestas-cliente-memoria-parejas.md, se reemplaza con él el archivo specs/respuestas-cliente.md del repositorio y se corrigen los criterios de la historia H5 de specs/spec.md que hablen de un tablero de 6 parejas, por ejemplo con este criterio: «Dado que el niño falló 2 veces una pareja de una actividad, cuando vuelve a jugar esa actividad, entonces el tablero muestra las parejas de la actividad y repite esa pareja». La aclaración está al final del archivo y en el anexo A.6. 

4. Se lee el contrato completo. Para el ejemplo de la guía, specs/contrato-mecanica.md tendría el contenido del recuadro, que es solo ilustrativo: la prueba test_mecanica_vidas.py que menciona no está en el paquete, porque ningún aprendiz tiene la mecánica Vidas; el anexo A contiene los contratos de las cinco mecánicas. 

```
# Contrato de la mecánica: Vidas
```

```
Las reglas, con sus valores, están en la sección Regla de la mecánica de
specs/respuestas-cliente.md. Este contrato fija los nombres que usan la prueba
tests/aceptacion/test_mecanica_vidas.py y el resto del código.
```

```
## Modelos nuevos
```

```
Ninguno. Las vidas existen solo durante la partida.
```

```
## Funciones de app/servicios/mecanica.py
```

```
- vidas_restantes(respuestas, vidas_iniciales=3) -> int: respuestas es una lista con
True por cada acierto y False por cada error. Cada error resta una vida, sin bajar de
0.
```

```
- actividad_terminada(respuestas, total_preguntas) -> bool: True cuando se
respondieron todas las preguntas o cuando no quedan vidas.
```

```
- al_registrar_intento(sesion, nino_id) -> None: no hace nada.
```

```
- progreso(sesion, nino_id) -> dict: devuelve {"vidas_iniciales": 3}.
```

```
## Endpoint
```

```
GET /api/progreso responde 200 con el resultado de progreso para el niño de la
sesión, o 401 sin sesión.
```

```
## Pantallas
```

- <mark>`/juego indica con cuántas vidas empieza cada actividad.`</mark> 

- <mark>`/juego/{id} muestra las vidas restantes con el símbolo ♥, resta una con cada error y termina la actividad cuando llegan a 0. El intento se registra con el total de preguntas de la actividad.`</mark> 

**Adaptación:** cada mecánica tiene un contrato distinto. Algunos agregan modelos, como Misiones e insignias y Memoria de parejas; otro agrega endpoints, como Memoria de parejas; y todos describen 

cambios en las pantallas. El prompt del paso 4 es el mismo para todos, porque el agente lee el contrato propio en specs/contrato-mecanica.md. 

### **Paso 3. Copiar la prueba de la mecánica y comprobar que falla** 

1. Del paquete se copia a tests/aceptacion solo la prueba de la mecánica propia: 

test_mecanica_niveles.py, test_mecanica_estrellas.py, test_mecanica_misiones.py, test_mecanica_memoria.py o test_mecanica_racha.py. 

2. Se ejecutan las pruebas: 

```
python -m pytest -v
```

**Comprobación:** pytest se detiene con ModuleNotFoundError: No module named 'app.servicios.mecanica' y el mensaje Interrupted: 1 error during collection. Es el rojo esperado: la prueba importa funciones de un módulo que todavía no existe, y pytest no puede reunir las pruebas. Cuando el módulo exista, la prueba fallará o pasará según la regla implementada. Con Misiones e insignias, el error es ImportError: cannot import name 'Mision' from 'app.modelos', porque la prueba importa primero el modelo nuevo; también es el rojo esperado. 

**Evidencia 4 para el PDF, parte 1 de 4:** captura del resultado de pytest con el error de importación de la prueba de la mecánica. 

### **Paso 4. Pedir la regla de la mecánica al agente** 

1. En el chat de Copilot se inicia una conversación nueva con New Chat. 

2. Se envía el prompt del recuadro. 

##### <mark>`## Rol`</mark> 

```
Actúa como desarrollador backend con experiencia en FastAPI, SQLModel y reglas de
juegos educativos.
```

##### <mark>`## Objetivo`</mark> 

```
Implementar la regla de la mecánica del proyecto, descrita en specs/contrato-
mecanica.md, y mostrar su estado al niño en las pantallas del juego.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, specs/respuestas-cliente.md, specs/contrato-mecanica.md,
app/modelos/__init__.py, app/datos_iniciales.py, app/servicios/fechas.py,
app/servicios/juego.py, app/rutas/juego.py, app/rutas/paginas.py,
app/templates/juego.html, app/templates/jugar.html, app/static/juego.js,
tests/aceptacion/conftest.py y el archivo tests/aceptacion/test_mecanica_*.py del
proyecto. La prueba es el contrato: si el código y la prueba no coinciden, se corrige
el código.
```

##### <mark>`## Restricciones`</mark> 

```
- La regla va en un archivo nuevo app/servicios/mecanica.py, con los nombres exactos
del contrato. Las funciones que calculan la regla no dependen de FastAPI.
- app/servicios/mecanica.py define siempre al_registrar_intento(sesion, nino_id) y
progreso(sesion, nino_id). POST /api/intentos llama a al_registrar_intento después de
guardar el intento. GET /api/progreso, en app/rutas/juego.py, devuelve progreso para
el niño de la sesión, o 401 sin sesión.
```

```
- Si el contrato define modelos nuevos, se agregan en app/modelos/__init__.py. Si
define endpoints adicionales, van en un router propio registrado en app/main.py.
```

```
- Las pantallas se modifican como indica la sección Pantallas del contrato, sin
```

```
cambiar las rutas de las páginas. Lo que el niño ve de la mecánica se obtiene de
progreso o de los endpoints del contrato.
- No modifiques ningún archivo de la carpeta tests, specs/contrato-mecanica.md ni
requirements.txt.
```

```
## Formato de salida
```

```
Antes de escribir código, muestra el plan con las rutas completas de los archivos y
espera mi aprobación.
```

##### <mark>`## Ejemplo`</mark> 

```
Con la mecánica Vidas, vidas_restantes([True, False, False]) devuelve 1, y en
/juego/{id} la actividad termina en el tercer error aunque queden preguntas.
```

```
## Criterio de éxito
```

```
python -m pytest -v pasa todas las pruebas, incluida la prueba de la mecánica, y ruff
check . no reporta errores. Si después de 3 intentos no se cumple, detente y explica
el problema.
```

**Adaptación:** en la sección Ejemplo se escribe un caso del contrato propio, con valores exactos. Para Estrellas, por ejemplo: estrellas_por_intento(4, 5) devuelve 2, y al terminar una actividad con 4 de 5 

aciertos la pantalla muestra ★★. El resto del prompt se envía sin cambios. 

3. Se lee el plan. Debe crear app/servicios/mecanica.py, modificar app/rutas/juego.py y las pantallas que indica el contrato y, si el contrato lo pide, <mark>`app/modelos/__init__.py`</mark> , app/datos_iniciales.py, app/servicios/fechas.py y app/main.py. No debe mencionar ningún archivo de la carpeta tests ni specs/contrato-mecanica.md. 

**Evidencia 4 para el PDF, parte 2 de 4:** antes de aprobar, captura del plan con las rutas completas de los archivos. 

4. Cuando el plan sea correcto, se le responde: Aprobado, procede. 

### **Paso 5. Revisar el cambio antes de aceptarlo** 

Antes de seleccionar Keep, se revisa en el diff: 

- Los nombres de las funciones de app/servicios/mecanica.py coinciden con los del contrato, letra por letra. 

- Las funciones de la regla no importan nada de fastapi y no leen la sesión del navegador: reciben la sesión de base de datos, el id del niño o los datos que necesitan. 

- Los valores de la regla son los de specs/respuestas-cliente.md, por ejemplo 80 % para Niveles, 70 % para Estrellas o 60 % para Misiones e insignias, y están escritos una sola vez, en una constante con nombre, por ejemplo UMBRAL = 80. 

- En app/rutas/juego.py, POST /api/intentos llama a al_registrar_intento después de guardar el intento, y GET /api/progreso recibe el niño con nino_actual. 

- Ningún archivo de la carpeta tests ni specs/contrato-mecanica.md aparece entre los cambios. 

### **Paso 6. Verificar** 

```
python -m pytest -v
ruff check .
```

**Comprobación:** todas las pruebas pasan, incluidas las de la prueba de la mecánica, y Ruff responde All checks passed! Si no pasan después de tres intentos, se sigue la ruta de salida de la actividad 1, paso 7. 

**Evidencia 4 para el PDF, parte 3 de 4:** captura del resultado de pytest con todas las pruebas en verde y del resultado de ruff check . 

**Prueba en el navegador** 

1. Si el contrato agregó modelos o campos, se elimina la base de datos local, porque crear_tablas() no agrega columnas a las tablas que ya existen. Si Remove-Item indica que el archivo no existe, se continúa con el comando siguiente. En la terminal Command Prompt, el primer comando es del plataforma.db. 

```
Remove-Item plataforma.db
uvicorn app.main:app --reload
```

2. Se entra con un niño y se comprueba lo que indica la sección Pantallas del contrato. Para Vidas: /juego indica que cada actividad empieza con 3 vidas; en una actividad se responden 3 preguntas de forma incorrecta y la actividad termina con el mensaje de que no quedan vidas. 

3. Se abre http://127.0.0.1:8000/api/progreso y se comprueba que la respuesta tiene la forma del contrato. Se detiene el servidor con Ctrl+C. 

**Evidencia 4 para el PDF, parte 4 de 4:** captura de la pantalla del juego en la que se vea la mecánica funcionando y captura de /api/progreso. 

### **Paso 7. Integrar y publicar** 

Se aplica el procedimiento de la sección 3, con la rama taller-9/mecanica, el mensaje de commit Agrega la regla de la mecánica y el título de pull request Taller 9: regla de la mecánica. En prompts/taller-9mvp.md se registra la sección Regla de la mecánica. 

**Verificación en Render:** desde el celular se juega una actividad en la dirección pública y se comprueba que la mecánica funciona como en el equipo local. 

## **7. Actividad 4: acceso del docente** 

**Para qué sirve:** hasta ahora, cualquier persona que conozca la dirección de la API puede crear, modificar o eliminar actividades. En esta actividad se agrega el usuario docente, con una contraseña guardada como hash, y se protege la gestión de actividades. Son las prácticas mínimas de seguridad que exige cualquier aplicación publicada: autenticar a quien administra, guardar las contraseñas de forma segura y mantener los secretos fuera del código. 

#### **Contrato del acceso del docente** 

|Elemento|Contrato|
|---|---|
|Modelo Docente|id, usuario y hash_contrasena; usuario es único|
|app/servicios/seguridad.py|generar_hash(contrasena) y<br>verificar_contrasena(contrasena, hash_guardado),<br>con PBKDF2-SHA256,600 000 repeticionesyuna sal|



|Elemento|Contrato|
|---|---|
||aleatoria de 16 bytes|
|app/servicios/docentes.py|crear_docente(sesion, usuario, contrasena) y<br>autenticar(sesion, usuario, contrasena), que<br>devuelve el docente o None|
|POST /api/docente/ingreso|Recibe usuario y contrasena; abre la sesión del<br>docente. 200 con el usuario, o 401|
|POST /api/docente/salida|Cierra la sesión del docente. 204|
|POST, PUT y DELETE de /api/actividades|401 sin el docente en la sesión. GET sigue siendo<br>público|
|GET /docente/ingreso|Página con el formulario de usuario y contraseña; al<br>enviarlo, 303 a /docente/reporte|
|Docente inicial|Al iniciar, si existe DOCENTE_CONTRASENA y no hay<br>ningún docente, se crea el usuario docente con esa<br>contraseña|



### **Paso 1. Crear la rama de trabajo** 

Se crea la rama taller-9/docente con el procedimiento de la sección 3. 

### **Paso 2. Copiar las pruebas y comprobar que fallan** 

1. Del paquete del taller 9 se copia tests/aceptacion/test_docente.py a la carpeta tests/aceptacion del repositorio. 

2. Del paquete se copia también tests/aceptacion/test_actividades.py, y Windows pregunta si se reemplaza el archivo del taller 8: se elige reemplazar. Es la nueva versión del contrato de la historia H1, que se explica en la sección 2. 

3. Para ver qué cambió, se ejecuta git diff tests/aceptacion/test_actividades.py. Las líneas en rojo usan la fixture cliente y las líneas en verde usan cliente_docente: las pruebas son las mismas, pero ahora se ejecutan con el docente autenticado. Se sale de la vista con la tecla q. 

4. Se ejecutan las pruebas: 

```
python -m pytest -v
```

**Comprobación:** pytest se detiene con ImportError: cannot import name 'Docente' from 'app.modelos' y el mensaje Interrupted: 1 error during collection. Es el rojo esperado: la prueba importa el modelo Docente y los servicios del docente, que todavía no existen. 

**Evidencia 5 para el PDF, parte 1 de 4:** captura del resultado de git diff de test_actividades.py y del error de importación de pytest. 

### **Paso 3. Pedir el acceso del docente al agente** 

1. En el chat de Copilot se inicia una conversación nueva con New Chat. 

#### 2. Se envía el prompt del recuadro. 

##### <mark>`## Rol`</mark> 

```
Actúa como desarrollador backend con experiencia en FastAPI y en seguridad de
aplicaciones web.
```

##### <mark>`## Objetivo`</mark> 

```
Implementar el acceso del docente con usuario y contraseña, y proteger la gestión de
actividades para que solo el docente pueda crear, modificar o eliminar actividades.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, specs/spec.md, app/modelos/__init__.py, app/rutas/dependencias.py,
app/rutas/actividades.py, app/rutas/paginas.py, app/datos_iniciales.py, app/main.py,
.env.example, tests/aceptacion/conftest.py, tests/aceptacion/test_docente.py y
tests/aceptacion/test_actividades.py. Las pruebas son el contrato: si el código y la
prueba no coinciden, se corrige el código.
Contrato:
- Modelo Docente en app/modelos/__init__.py con id, usuario, que es único, y
hash_contrasena.
- app/servicios/seguridad.py: generar_hash(contrasena) -> str y
verificar_contrasena(contrasena, hash_guardado) -> bool, con hashlib.pbkdf2_hmac y
SHA-256, 600 000 iteraciones y una sal aleatoria de 16 bytes por contraseña,
guardados en el formato pbkdf2_sha256$iteraciones$sal$hash. La comparación usa
hmac.compare_digest.
- app/servicios/docentes.py: crear_docente(sesion, usuario, contrasena) -> Docente y
autenticar(sesion, usuario, contrasena) -> Docente | None.
- POST /api/docente/ingreso con {"usuario", "contrasena"}: guarda docente_id en la
sesión y responde 200 con {"usuario"}, o 401 si los datos no son correctos.
- POST /api/docente/salida: 204 y borra docente_id de la sesión.
- POST, PUT y DELETE de /api/actividades responden 401 sin docente en la sesión. GET
sigue siendo público.
```

```
- GET /docente/ingreso: página con un formulario con los campos name="usuario" y
name="contrasena". Si los datos son correctos, POST /docente/ingreso redirige con 303
a /docente/reporte; si no, muestra de nuevo el formulario con un aviso.
- Al iniciar la aplicación, si existe la variable de entorno DOCENTE_CONTRASENA y no
hay ningún docente, se crea el docente con usuario docente y esa contraseña.
```

##### <mark>`## Restricciones`</mark> 

```
- La contraseña nunca se guarda, nunca se muestra en la terminal y nunca se escribe
en el código: solo se guarda su hash.
```

```
- La función docente_actual, que responde 401 sin docente en la sesión, va en
app/rutas/dependencias.py y se usa con Annotated.
```

```
- Las rutas del docente van en app/rutas/docente.py con tags=["Docente"].
- La creación del docente inicial va en app/datos_iniciales.py y se llama desde el
ciclo de vida de app/main.py, aunque la base de datos ya tenga datos.
- En .env.example se agrega la línea DOCENTE_CONTRASENA= sin valor, con un comentario
que explique para qué sirve.
- No uses bibliotecas externas para el hash. No modifiques ningún archivo de la
carpeta tests ni requirements.txt.
```

##### <mark>`## Formato de salida`</mark> 

```
Antes de escribir código, muestra el plan con las rutas completas de los archivos y
espera mi aprobación.
```

```
## Ejemplo
```

```
Sin ingreso, POST /api/actividades responde 401. Después de POST /api/docente/ingreso
con {"usuario": "docente", "contrasena": "clave-de-prueba-123"}, la misma petición
responde 201.
```

```
## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de
tests/aceptacion/test_docente.py y tests/aceptacion/test_actividades.py, y ruff check
. no reporta errores. Si después de 3 intentos no se cumple, detente y explica el
problema.
```

**Adaptación:** este prompt se envía sin cambios. La contraseña del ejemplo es la que usan las pruebas, no la contraseña del docente del proyecto. 

3. Se lee el plan. Debe crear app/servicios/seguridad.py, app/servicios/docentes.py, app/rutas/docente.py y una plantilla, por ejemplo app/templates/docente_ingreso.html, y modificar <mark>`app/modelos/__init__.py`</mark> , app/rutas/dependencias.py, app/rutas/actividades.py, app/rutas/paginas.py, app/datos_iniciales.py, app/main.py y .env.example. No debe mencionar ningún archivo de la carpeta tests ni requirements.txt. 

**Evidencia 5 para el PDF, parte 2 de 4:** antes de aprobar, captura del plan con las rutas completas de los archivos. 

4. Cuando el plan sea correcto, se le responde: Aprobado, procede. 

### **Paso 4. Revisar el cambio antes de aceptarlo** 

Antes de seleccionar Keep, se revisa en el diff: 

- En app/servicios/seguridad.py, la sal se genera con secrets.token_bytes(16), con secrets.token_hex(16) o con os.urandom(16) en cada llamada a generar_hash, y verificar_contrasena usa hmac.compare_digest. 

- Ninguna contraseña aparece escrita en los archivos de app, y ningún print ni registro muestra la contraseña. 

- En app/rutas/actividades.py, las funciones de POST, PUT y DELETE reciben el docente con la dependencia docente_actual; las de GET no la reciben. 

- En app/datos_iniciales.py, la contraseña se lee con os.getenv("DOCENTE_CONTRASENA"), y si la variable no existe no se crea ningún docente. 

- .env.example tiene la línea DOCENTE_CONTRASENA= sin valor. 

### **Paso 5. Verificar** 

```
python -m pytest -v
ruff check .
```

**Comprobación:** todas las pruebas pasan, incluidas las de tests/aceptacion/test_docente.py y las 12 de la nueva versión de tests/aceptacion/test_actividades.py, y Ruff responde All checks passed! Si no pasan después de tres intentos, se sigue la ruta de salida de la actividad 1, paso 7. 

**Evidencia 5 para el PDF, parte 3 de 4:** captura del resultado de pytest con todas las pruebas en verde y del resultado de ruff check . 

**Prueba en /docs** 

1. En la terminal se define la contraseña del docente y se inicia el servidor. La variable solo existe en esa terminal y hasta que se cierre; por eso se define antes de iniciar el servidor, en la misma terminal. Se usa la contraseña inventada que se preparó en la sección 1. En la terminal Command Prompt, el primer comando es set DOCENTE_CONTRASENA=musica-docente-2026. 

```
$env:DOCENTE_CONTRASENA = "musica-docente-2026"
uvicorn app.main:app --reload
```

2. Se abre http://127.0.0.1:8000/docs. En la sección Actividades se ejecuta POST /api/actividades con Try it out y el ejemplo que propone la página. La respuesta debe ser 401. 

3. En la sección Docente se ejecuta POST /api/docente/ingreso con {"usuario": "docente", 

   - "contrasena": "musica-docente-2026"}. La respuesta debe ser 200 con {"usuario": "docente"}. 

4. Se repite POST /api/actividades: con Try it out se reemplaza el cuerpo de ejemplo por el del recuadro siguiente y se selecciona Execute. La respuesta debe ser 201, porque el navegador ahora envía la cookie de sesión del docente. Se detiene el servidor con Ctrl+C. 

<mark>`{"titulo": "Instrumentos de percusión", "descripcion": "Actividad creada desde /docs.", "orden": 4, "preguntas": [{"enunciado": "¿Qué instrumento se toca con baquetas?", "opciones": ["Tambor", "Flauta", "Violín"], "respuesta_correcta": "Tambor"}, {"enunciado": "¿Qué instrumento se sacude para que suene?", "opciones": ["Maracas", "Piano", "Trompeta"], "respuesta_correcta": "Maracas"}, {"enunciado": "¿Qué instrumento tiene platillos?", "opciones": ["Batería", "Guitarra", "Arpa"], "respuesta_correcta": "Batería"}, {"enunciado": "¿Qué instrumento de madera se golpea con mazos?", "opciones": ["Marimba", "Flauta", "Violín"], "respuesta_correcta": "Marimba"}, {"enunciado": "¿Con qué se toca el tambor alegre?", "opciones": ["Con las manos", "Con un arco", "Soplando"], "respuesta_correcta": "Con las manos"}]}`</mark> **Adaptación:** en el comando y en el punto 3 de esta prueba se usa la contraseña inventada propia. El cuerpo del recuadro sirve para cualquier curso; si se prefiere, se cambian las preguntas por otras del curso propio, con 5 preguntas de 3 o 4 opciones. 

**Evidencia 5 para el PDF, parte 4 de 4:** captura de la respuesta 401 de POST /api/actividades antes del ingreso y captura de la respuesta 201 después del ingreso. En ninguna captura debe verse la contraseña. 

### **Paso 6. Configurar la contraseña en Render** 

La contraseña del docente se configura en Render antes de fusionar el pull request, para que el despliegue que sigue a la fusión ya cree el docente. 

1. En Render se abre el servicio plataforma-ludica y la pestaña Environment. 

2. Se selecciona Add Environment Variable y se escribe DOCENTE_CONTRASENA como Key y la contraseña inventada como Value. Puede ser la misma que se usó en el equipo local. 

3. Se selecciona Save Changes. Si Render ofrece varias opciones de guardado, se elige la que guarda y despliega de nuevo. 

En esta pestaña no se toma ninguna captura, porque muestra los valores de SECRET_KEY y de DOCENTE_CONTRASENA. 

### **Paso 7. Integrar y publicar** 

Se aplica el procedimiento de la sección 3, con la rama taller-9/docente, el mensaje de commit Agrega el acceso del docente y protege la gestión de actividades y el título de pull request Taller 9: acceso del docente. En prompts/taller-9-mvp.md se registra la sección Acceso del docente. 

**Verificación en Render:** en la dirección pública con /docs al final se repiten los puntos 2 a 4 de la prueba en /docs: 401 antes del ingreso y 201 después. 

## **8. Actividad 5: reporte de progreso** 

**Para qué sirve:** cada intento guardado es un dato; el reporte lo convierte en información para el docente. En esta actividad se construye la consulta que resume el avance de cada niño y la página donde el docente la lee. Es el último elemento del MVP: con él, el producto cumple el ciclo completo del encargo. 

**Contrato del reporte** 

|Elemento|Contrato|
|---|---|
|GET /api/reporte|Una fila por niño, ordenada por alias, con nino_id, alias, avatar,<br>intentos, actividades_completadas y tiempo_juego_segundos.<br>401 sin el docente en la sesión|
|actividades_completadas|Número de actividades distintas en las que el niño tiene al<br>menos un intento|
|tiempo_juego_segundos|Suma de la duración de todos los intentos del niño|
|Parámetro alias|Opcional. Filtra los niños cuyo alias contiene ese texto, sin<br>distinguir mayúsculas de minúsculas|
|GET /docente/reporte|Página con la tabla del reporte, el tiempo en minutos con un<br>decimal, un buscador por alias y el botón Salir. Sin el docente,<br>303 a /docente/ingreso|



### **Paso 1. Crear la rama de trabajo** 

Se crea la rama taller-9/reporte con el procedimiento de la sección 3. 

### **Paso 2. Copiar las pruebas y comprobar que fallan** 

1. Del paquete del taller 9 se copia tests/aceptacion/test_reporte.py a la carpeta tests/aceptacion del repositorio. 

2. Se ejecutan las pruebas con python -m pytest -v. 

**Comprobación:** las 5 pruebas de tests/aceptacion/test_reporte.py aparecen como FAILED. Las demás pruebas del proyecto siguen en verde. 

**Evidencia 6 para el PDF, parte 1 de 4:** captura del resultado de pytest con las pruebas de test_reporte.py en rojo. 

### **Paso 3. Pedir el reporte al agente** 

1. En el chat de Copilot se inicia una conversación nueva con New Chat. 

2. Se envía el prompt del recuadro. 

##### <mark>`## Rol`</mark> 

```
Actúa como desarrollador web con experiencia en FastAPI, SQLModel y Jinja2.
```

##### <mark>`## Objetivo`</mark> 

```
Implementar el reporte de progreso para el docente: por cada niño, cuántos intentos
hizo, cuántas actividades distintas completó y cuánto tiempo jugó, con un filtro por
alias.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, specs/spec.md, specs/respuestas-cliente.md, app/modelos/__init__.py,
app/rutas/dependencias.py, app/rutas/docente.py, app/rutas/paginas.py,
app/templates/base.html, app/static/estilos.css, tests/aceptacion/conftest.py y
tests/aceptacion/test_reporte.py. Las pruebas son el contrato: si el código y la
prueba no coinciden, se corrige el código.
Contrato:
```

```
- GET /api/reporte: 200 con una fila por niño, ordenada por alias, con {"nino_id",
"alias", "avatar", "intentos", "actividades_completadas", "tiempo_juego_segundos"}.
actividades_completadas cuenta las actividades distintas en las que el niño tiene al
menos un intento; tiempo_juego_segundos es la suma de duracion_segundos de sus
intentos. Responde 401 sin docente en la sesión.
```

```
- El parámetro opcional alias filtra los niños cuyo alias contiene ese texto, sin
distinguir mayúsculas de minúsculas.
```

```
- GET /docente/reporte: página con una tabla con el avatar, el alias, los intentos,
las actividades completadas y el tiempo de juego en minutos con un decimal; un
formulario de búsqueda por alias que usa el mismo filtro, y un botón Salir que envía
POST /docente/salir, que cierra la sesión del docente y redirige con 303 a
/docente/ingreso. Sin docente en la sesión, la página redirige con 303 a
/docente/ingreso.
```

##### <mark>`## Restricciones`</mark> 

```
- La consulta va en app/servicios/reporte.py; la ruta GET /api/reporte va en
app/rutas/docente.py y recibe el docente con la dependencia docente_actual.
- La página usa la plantilla app/templates/reporte.html, que extiende base.html y
reutiliza las clases de estilos.css.
```

```
- No modifiques ningún archivo de la carpeta tests ni requirements.txt.
```

##### <mark>`## Formato de salida`</mark> 

```
Antes de escribir código, muestra el plan con las rutas completas de los archivos y
espera mi aprobación.
```

##### <mark>`## Ejemplo`</mark> 

```
Si Colibrí hizo 3 intentos, de 60, 40 y 50 segundos, en 2 actividades distintas, su
fila incluye {"alias": "Colibrí", "intentos": 3, "actividades_completadas": 2,
"tiempo_juego_segundos": 150}, y la página muestra 2.5 minutos. GET
/api/reporte?alias=tort devuelve solo la fila de Tortuga.
```

##### <mark>`## Criterio de éxito`</mark> 

```
python -m pytest -v pasa todas las pruebas, incluidas las de
tests/aceptacion/test_reporte.py, y ruff check . no reporta errores. Si después de 3
intentos no se cumple, detente y explica el problema.
```

**Adaptación:** en la sección Ejemplo se usan los alias de la carga inicial propia. El contrato es el mismo para todos. 

3. Se lee el plan. Debe crear app/servicios/reporte.py y la plantilla app/templates/reporte.html, y modificar app/rutas/docente.py y app/rutas/paginas.py. No debe mencionar ningún archivo de la carpeta tests. 

**Evidencia 6 para el PDF, parte 2 de 4:** antes de aprobar, captura del plan con las rutas completas de los archivos. 

4. Cuando el plan sea correcto, se le responde: Aprobado, procede. 

### **Paso 4. Revisar el cambio antes de aceptarlo** 

Antes de seleccionar Keep, se revisa en el diff: 

- En app/servicios/reporte.py, las actividades completadas se cuentan sin repetir, por ejemplo con len({intento.actividad_id for intento in intentos}), y los niños sin intentos aparecen con 0. 

- El filtro compara en minúsculas, por ejemplo alias.lower() in nino.alias.lower(). 

- La ruta GET /api/reporte recibe el docente con docente_actual, y la página redirige si no hay docente. 

- La conversión de segundos a minutos se hace en la plantilla o en la página, no en la API, que conserva los segundos. 

### **Paso 5. Verificar** 

```
python -m pytest -v
ruff check .
```

**Comprobación:** todas las pruebas pasan, incluidas las 5 de tests/aceptacion/test_reporte.py, y Ruff responde All checks passed! Si no pasan después de tres intentos, se sigue la ruta de salida de la actividad 1, paso 7. 

**Evidencia 6 para el PDF, parte 3 de 4:** captura del resultado de pytest con todas las pruebas en verde y del resultado de ruff check . 

#### **Prueba en el navegador con dos usuarios** 

Cada ventana privada tiene sus propias cookies. Así se puede tener al niño en una ventana normal y al docente en una ventana privada, al mismo tiempo, sin que una sesión reemplace a la otra. 

1. En la terminal se define DOCENTE_CONTRASENA, como en la actividad 4, y se inicia el servidor. 

2. En una ventana normal se entra como un niño por http://127.0.0.1:8000/entrar y se juegan dos actividades. 

3. Se abre una ventana privada con Ctrl+Shift+N, se entra por http://127.0.0.1:8000/docente/ingreso con el usuario docente y la contraseña inventada, y se comprueba que el reporte muestra los intentos, las actividades completadas y el tiempo del niño. 

4. En la ventana del niño se juega otra actividad; en la ventana del docente se recarga el reporte y se comprueba que los valores aumentaron. 

5. En el buscador del reporte se escribe parte de un alias en minúsculas y se comprueba que la tabla muestra solo ese niño. Se detiene el servidor con Ctrl+C. 

**Evidencia 6 para el PDF, parte 4 de 4:** captura de las dos ventanas lado a lado: el juego del niño y el reporte del docente con sus datos. 

### **Paso 6. Integrar y publicar** 

Se aplica el procedimiento de la sección 3, con la rama taller-9/reporte, el mensaje de commit Agrega el reporte de progreso del docente y el título de pull request Taller 9: reporte de progreso. En prompts/taller-9-mvp.md se registra la sección Reporte de progreso. 

**Verificación en Render:** en la dirección pública con /docente/ingreso al final se entra como docente y se abre el reporte. Antes se juega una actividad como niño desde el celular y, en seguida, se consulta el reporte: la actividad aparece en la fila del niño. Si la aplicación se suspende entre las dos acciones, el intento se pierde y se repite la prueba. 

## **9. Actividad 6: versión 1.0** 

**Para qué sirve:** un producto se entrega cuando el cliente puede usarlo, otra persona puede instalarlo y mantenerlo, y el equipo sabe exactamente qué versión está en producción. En esta actividad se documenta el producto, se verifica cada historia de la especificación en la aplicación publicada y se marca la versión 1.0. 

### **Paso 1. Crear la rama de trabajo** 

Se crea la rama taller-9/version-1 con el procedimiento de la sección 3. 

### **Paso 2. Redactar el README con el agente** 

1. En el chat de Copilot se inicia una conversación nueva con New Chat. 

2. Se envía el prompt del recuadro. 

##### <mark>`## Rol`</mark> 

```
Actúa como redactor técnico con experiencia en la documentación de proyectos de
software.
```

##### <mark>`## Objetivo`</mark> 

```
Reescribir README.md para la versión 1.0 de la plataforma lúdica, de modo que otra
persona pueda entender el producto, ejecutarlo en su equipo y publicarlo.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, STATE.md, specs/spec.md, specs/respuestas-cliente.md, specs/contrato-
mecanica.md, app/proyecto.py, requirements.txt, .env.example, render.yaml y
.github/workflows.
```

##### <mark>`## Restricciones`</mark> 

```
- El README tiene estas secciones, en este orden: Descripción, con el curso, la
mecánica y a quién sirve; Funcionalidades, con una línea por historia de
specs/spec.md; Requisitos; Ejecución local, con la creación del entorno virtual, la
instalación de dependencias, la definición de SECRET_KEY y DOCENTE_CONTRASENA en
PowerShell y el inicio del servidor; Pruebas, con pytest y Ruff; Despliegue, con
```

```
Render, la variable DOCENTE_CONTRASENA y el CI; Dirección pública, tomada de
URL_PUBLICA en app/proyecto.py; Limitaciones conocidas.
```

```
- En Limitaciones conocidas se explica que en Render la base de datos es SQLite en un
disco temporal; que en el plan gratuito ese disco se borra con cada despliegue y al
reactivar el servicio después de una suspensión por inactividad; que con él se
pierden los intentos, y que el contenido inicial y el docente se crean de nuevo al
iniciar. También se explica que GET /api/actividades es público y muestra las
respuestas correctas, y que los aciertos de cada intento los envía el navegador.
- Cada comando va en un bloque de código y se puede copiar tal como está. Donde se
necesite una contraseña o una clave, se escribe un valor de ejemplo entre corchetes,
por ejemplo [contraseña del docente].
```

```
- Lenguaje académico, neutro e impersonal, sin expresiones coloquiales.
```

```
- Solo modifica README.md.
```

##### <mark>`## Formato de salida`</mark> 

```
Antes de escribir, muestra el índice de secciones con una línea sobre el contenido de
cada una y espera mi aprobación.
```

##### <mark>`## Criterio de éxito`</mark> 

<mark>`README.md tiene las ocho secciones, no contiene contraseñas ni claves reales, y python -m pytest -v y ruff check . siguen sin errores.`</mark> **Adaptación:** este prompt se envía sin cambios: el agente toma el curso y la mecánica de los archivos del proyecto. 

3. Se aprueba el índice si tiene las ocho secciones. Al terminar, antes de seleccionar Keep, se abre la vista previa del README con Ctrl+Shift+V y se verifica que cada comando de Ejecución local funciona al escribirlo en una terminal nueva. 

### **Paso 3. Actualizar la versión, el estado y las lecciones** 

1. En app/proyecto.py se cambia VERSION = "0.1.0" por VERSION = "1.0.0". 

2. En STATE.md se actualizan las tres secciones: el estado actual (MVP completo, versión 1.0), las decisiones tomadas en el taller con su motivo, por ejemplo la revisión de respuestas en el servidor o el hash de la contraseña, y el siguiente paso, que puede ser una de las actividades extra. 

3. En la sección Lecciones aprendidas de AGENTS.md se agrega al menos una regla por cada error que cometió el agente en el taller. Si el agente no cometió errores, se agrega la regla sobre las fechas, que evita un error frecuente: «Los campos datetime se declaran con sa_column=Column(DateTime) y se guardan en hora de Colombia, porque SQLModel rechaza fechas sin zona horaria en otras columnas». 

4. Se revisa que prompts/taller-9-mvp.md tenga las secciones de las actividades 1 a 5 y que no quede ningún texto entre corchetes sin reemplazar. Si falta un prompt, se toma de promptstaller-9.md del paquete, con la adaptación aplicada. 

### **Paso 4. Integrar y publicar** 

Se aplica el procedimiento de la sección 3, con la rama taller-9/version-1, el mensaje de commit Documenta la versión 1.0 y el título de pull request Taller 9: versión 1.0. Antes del commit se registra en prompts/taller-9-mvp.md la sección Versión 1.0, con el prompt del README. 

**Verificación en Render:** la página de inicio de la dirección pública muestra Versión 1.0.0 en el pie, y la portada del repositorio en GitHub muestra el nuevo README. 

**Evidencia 7 para el PDF:** captura de la sección Lecciones aprendidas de AGENTS.md en GitHub, en la rama main. 

### **Paso 5. Hacer el recorrido de aceptación en Render** 

El recorrido de aceptación es la verificación que haría el cliente antes de recibir el producto: cada historia de la especificación se comprueba en la aplicación publicada, no en el equipo local. Se hace después de la integración, en la dirección pública, preferiblemente desde un celular para la parte del niño. Las historias del niño y del docente se verifican en una misma sesión de trabajo, sin dejar inactiva la aplicación, porque Render borra los intentos al reactivar un servicio suspendido. 

1. En el documento de evidencias se crea una tabla con las columnas de la tabla siguiente y una fila por cada historia de specs/spec.md. 

2. Para cada historia se realiza en Render lo que dice su criterio de aceptación principal y se anota el resultado observado. 

3. Si una historia no se cumple, se corrige en una rama nueva, con su prueba, y se integra con el procedimiento de la sección 3 antes de continuar. Para la mecánica Niveles, el criterio del mejor porcentaje por nivel en el reporte del docente se cumple con el extra 1; si no se hizo, se anota como pendiente en la tabla y no impide la entrega. 

|Historia|Qué se hizo en Render|Resultado observado|¿Se cumple?|
|---|---|---|---|
|H1|Por ejemplo: el docente creó una actividad|La actividad aparece en|Sí|
||desde /docs después de ingresar|/api/actividades||
|H2 a H6|Una fila por historia|||



**Evidencia 8 para el PDF:** la tabla del recorrido de aceptación completa, con una captura de Render por cada historia, en la que se vea la dirección pública. 

### **Paso 6. Marcar la versión** 

Desde main actualizada se crea la etiqueta de la versión y se publica: 

```
git switch main
git pull
git tag v1.0
git push origin v1.0
```

**Comprobación:** en GitHub, en la sección Tags del repositorio, aparece la etiqueta v1.0. 

**Evidencia 9 para el PDF:** captura de la pestaña Pull requests, sección Closed, con al menos los seis pull requests de las actividades como Merged, y captura de la sección Tags con la etiqueta v1.0. 

## **10. Actividades extra** 

Estas actividades son opcionales y se hacen después de completar el mínimo obligatorio, incluida la etiqueta v1.0. Cada una se hace en una rama nueva, con prueba primero y con su pull request, siguiendo el procedimiento de la sección 3. 

### **Extra 1. La mecánica en el reporte del docente** 

Se agrega al reporte una columna con el estado de la mecánica de cada niño, por ejemplo el total de estrellas, los niveles abiertos, las insignias ganadas, las parejas con fallos o la racha actual. Para la mecánica Niveles, las respuestas del cliente piden además el mejor porcentaje de cada nivel. Se trabaja en la rama extra/reporte-mecanica. 

##### <mark>`## Rol`</mark> 

```
Actúa como desarrollador web con experiencia en FastAPI, SQLModel y Jinja2.
```

##### <mark>`## Objetivo`</mark> 

```
Agregar a la página /docente/reporte una columna con el estado de la mecánica de cada
niño, tomado de progreso(sesion, nino_id) de app/servicios/mecanica.py.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, specs/respuestas-cliente.md, specs/contrato-mecanica.md,
app/servicios/mecanica.py, app/servicios/reporte.py, app/rutas/paginas.py y
app/templates/reporte.html.
```

```
## Restricciones
```

- <mark>`GET /api/reporte no cambia: la columna se agrega solo en la página.`</mark> 

```
- La columna muestra un resumen legible para el docente, no el JSON de progreso.
- Escribe primero la prueba en tests/test_reporte_mecanica.py: con un niño que tiene
un intento, la página del reporte muestra el valor de su mecánica. La prueba define
sus propias fixtures con una base de datos en memoria, con el mismo método de
tests/aceptacion/conftest.py, sin mover ni modificar ese archivo.
- No modifiques las pruebas existentes ni agregues dependencias.
```

```
## Formato de salida
```

```
Antes de escribir código, muestra el plan con las rutas completas de los archivos y
espera mi aprobación.
```

```
## Criterio de éxito
```

```
python -m pytest -v pasa todas las pruebas y ruff check . no reporta errores. Si
después de 3 intentos no se cumple, detente y explica el problema.
```

### **Extra 2. Exportar el reporte a CSV** 

Se agrega la ruta GET /docente/reporte.csv, que descarga el reporte en formato CSV, con una fila por niño y el tiempo de juego en minutos, y un enlace Descargar CSV en la página del reporte. Se trabaja en la rama extra/reporte-csv. 

##### <mark>`## Rol`</mark> 

```
Actúa como desarrollador backend con experiencia en FastAPI.
```

##### <mark>`## Objetivo`</mark> 

```
Agregar la ruta GET /docente/reporte.csv, que descarga el reporte de progreso en
formato CSV, y un enlace Descargar CSV en la página /docente/reporte.
```

##### <mark>`## Contexto`</mark> 

```
Lee AGENTS.md, app/servicios/reporte.py, app/rutas/paginas.py,
app/templates/reporte.html y tests/aceptacion/conftest.py.
```

```
## Restricciones
```

```
- El archivo tiene las columnas alias, intentos, actividades_completadas y
minutos_de_juego, separadas por coma, con una fila por niño, y se genera con el
módulo csv de la biblioteca estándar.
```

```
- La respuesta usa media_type="text/csv" y la cabecera Content-Disposition con el
nombre reporte.csv.
```

```
- Sin docente en la sesión, la ruta redirige con 303 a /docente/ingreso, igual que la
página del reporte.
```

```
- El parámetro alias funciona igual que en la página.
```

```
- Escribe primero la prueba en tests/test_reporte_csv.py. La prueba define sus
propias fixtures con una base de datos en memoria, con el mismo método de
tests/aceptacion/conftest.py, sin mover ni modificar ese archivo.
```

```
- No modifiques las pruebas existentes ni agregues dependencias.
```

```
## Formato de salida
```

```
Antes de escribir código, muestra el plan con las rutas completas de los archivos y
espera mi aprobación.
```

```
## Criterio de éxito
```

<mark>`python -m pytest -v pasa todas las pruebas y ruff check . no reporta errores. Si después de 3 intentos no se cumple, detente y explica el problema.`</mark> **Evidencia 10 para el PDF (opcional):** captura del extra funcionando en Render y del pull request fusionado. 

## **11. Problemas frecuentes** 

|Problema|Solución|
|---|---|
|Al iniciar o en pytest aparece<br>ModuleNotFoundError: No module named<br>'itsdangerous'|La dependencia no está instalada en el entorno<br>activo. Se verifica que la terminal empiece por<br>(.venv) y se ejecuta pip install -r requirements.txt.|
|Aparece AssertionError: SessionMiddleware<br>must be installed to access request.session|app/main.py no registra el middleware. Se le pide al<br>agente: Registra SessionMiddleware en<br>app/main.py con secret_key tomado de<br>SECRET_KEY, como indica el contrato.|
|La sesión del niño o del docente se pierde cada<br>vez que se guarda un archivo|Sin SECRET_KEY, la aplicación usa una clave<br>temporal que cambia en cada reinicio, y uvicorn --<br>reload reinicia al guardar. Es normal en desarrollo.<br>Para evitarlo, antes de iniciar el servidor se ejecuta<br>en la misma terminal $env:SECRET_KEY = "una-<br>clave-local-de-desarrollo".|
|Al registrar un intento aparece ValueError:<br>Datetime values must have timezone<br>information|El campo fecha de Intento no declara su columna.<br>Se le pide al agente: Declara fecha con<br>sa_column=Column(DateTime) y guarda la hora de<br>Colombia con ahora_colombia().|
|Ruff muestra B008 Do not perform function<br>call Form in argument defaults|Se le pide al agente: Recibe los campos de<br>formulario con Annotated[str, Form()]. Se escribe la|



|Problema|Solución|
|---|---|
||lección en AGENTS.md.|
|Al enviar un formulario aparece Form data<br>requires "python-multipart" to be installed|La biblioteca está en requirements.txt desde la<br>plantilla, pero no en el entorno activo. Se ejecuta<br>pip install -r requirements.txt.|
|Las pruebas de páginas fallan con la clase de<br>prueba, pero la página funciona en el<br>navegador|La página abre su propia sesión de base de datos en<br>lugar de usar la dependencia. Se le pide al agente:<br>Las páginas reciben la sesión de base de datos con la<br>misma dependencia de la API, para que las pruebas<br>usen su base de datos en memoria.|
|En la actividad 1, después de elegir el avatar, el<br>navegador muestra {"detail":"Not Found"}|Es el resultado esperado: la página /juego se<br>construye en la actividad 2.|
|En la actividad 4, después del ingreso del<br>docente, el navegador muestra {"detail":"Not<br>Found"}|Es el resultado esperado: la página<br>/docente/reporte se construye en la actividad 5.|
|pytest se detiene con ModuleNotFoundError:<br>No module named 'app.servicios.mecanica' o<br>'app.servicios.docentes' después de terminar<br>la actividad|El agente creó el archivo con otro nombre o en otra<br>carpeta. Se le indica la ruta exacta del contrato:<br>app/servicios/mecanica.py o<br>app/servicios/docentes.py.|
|pytest muestra ImportError: cannot import<br>name con el nombre de una función de la<br>mecánica, después de que el agente terminó la<br>actividad|Un nombre no coincide con el contrato. Se corrige el<br>nombre en app/servicios/mecanica.py, nunca en la<br>prueba.|
|La aplicación muestra sqlite3.OperationalError:<br>no such column o no such table|plataforma.db se creó antes de un cambio del<br>modelo, y crear_tablas() no modifica tablas<br>existentes. Se detiene el servidor, se ejecuta<br>Remove-Item plataforma.db y se inicia de nuevo.|
|Después de la actividad 4, las pruebas de<br>test_actividades.py responden 401|No se reemplazó test_actividades.py por la versión<br>del paquete del taller 9. Se copia de nuevo desde el<br>paquete y se elige reemplazar.|
|En el equipo local, el ingreso del docente<br>responde 401 con la contraseña correcta|La variable DOCENTE_CONTRASENA no se definió en<br>la terminal donde se inició el servidor, o el docente<br>se creó antes con otra contraseña. Se detiene el<br>servidor, se ejecuta Remove-Item plataforma.db, se<br>define la variable en esa misma terminal y se inicia<br>de nuevo.|
|En Render, el ingreso del docente responde|La variable DOCENTE_CONTRASENA no está en la<br>pestaña Environment,o se agregó singuardar. Se|



|Problema|Solución|
|---|---|
|401|agrega, se selecciona Save Changes y se espera el<br>despliegue con el estado Live.|
|El agente escribió una contraseña en el código<br>o en un archivo de configuración|Se selecciona Undo en ese archivo y se le recuerda<br>la restricción. Si el cambio ya se subió a GitHub, se<br>cambia esa contraseña en Render y en el equipo<br>local, porque quedó expuesta en el historial.|
|En el celular, la pantalla muestra la versión<br>anterior después de un despliegue|El navegador usó una copia guardada de la página o<br>de sus archivos. Se recarga la página; si persiste, se<br>cierra la pestaña y se abre de nuevo.|
|Los cambios de juego.js o de estilos.css no<br>aparecen en el navegador del equipo|El navegador usa una copia guardada. Se recarga<br>con Ctrl+F5.|
|/api/progreso o /api/yo responde 401 en el<br>navegador mientras se juega|La sesión se perdió, por ejemplo por un reinicio del<br>servidor sin SECRET_KEY. Se entra de nuevo por<br>/entrar.|
|En la actividad 5, al entrar como docente se<br>cierra la sesión del niño, o al revés|Las dos sesiones comparten la misma cookie si se<br>usan en la misma ventana. El niño se usa en una<br>ventana normal y el docente en una ventana<br>privada.|
|El commit se detiene con Pruebas Failed|El hook de pre-commit encontró pruebas en rojo. Se<br>corrige el código hasta que python -m pytest -v pase<br>y se repite el commit. Nunca se usa git commit --no-<br>verify.|
|El agente modificó un archivo de la carpeta<br>tests|Se selecciona Undo en ese archivo; si el cambio ya<br>se aceptó, se copia de nuevo el archivo desde el<br>paquete del taller 9. Se le recuerda la restricción al<br>agente y se escribe la lección en AGENTS.md.|
|El agente escribe código sin mostrar antes el<br>plan|Se selecciona Undo en los archivos modificados, se<br>verifica que el chat esté en modo Interactive con<br>permisos Manual y se envía de nuevo el prompt<br>completo.|
|Se agota la cuota de Copilot|Lo que falte se hace con OpenCode y el mismo<br>prompt: primero con el agente Plan, para revisar el<br>plan, y después con el agente Build. En el registro de<br>prompts se anota la herramienta usada.|
|Al hacer commit aparece Executable`pytest`<br>not found o Executable`ruff`not found|El commit se hizo desde una terminal sin el entorno<br>virtual activo. Se activa con .venv\Scripts\activate y|



|Problema|Solución|
|---|---|
||se repite el commit desde esa terminal.|
|uvicorn muestra [WinError 10048] o address<br>already in use|Otro servidor ocupa el puerto 8000. En el panel<br>Terminal se cierra, con el icono de la papelera, cada<br>terminal que ejecuta uvicorn, y se inicia de nuevo el<br>servidor.|
|Remove-Item responde que el archivo está<br>siendo utilizado por otro proceso|El servidor sigue en marcha en alguna terminal. Se<br>detiene con Ctrl+C en esa terminal, o se cierra la<br>terminal, y se repite el comando.|
|git switch main responde que hay cambios sin<br>guardar|Quedaron cambios sin commit en la rama de la<br>actividad anterior. Se vuelve a esa rama, se hace el<br>commit y el push, y se repite el procedimiento de<br>integración.|
|git push responde rejected o fetch first|Se ejecuta git pull y después git push.|
|Compare & pull request no aparece en GitHub|Se abre la pestaña Pull requests, se selecciona New<br>pull request y se elige main como base y la rama de<br>la actividad como compare.|
|El botón Merge pull request está deshabilitado|El CI aún no termina o tiene un error. Se espera el<br>resultado o se abre el detalle para corregir el error.|
|La terminal queda dentro de git log o git diff|Se presiona la tecla q para salir.|
|Git muestra el aviso LF will be replaced by CRLF|Es un aviso de Windows sobre el final de las líneas.<br>No afecta el trabajo y se continúa con el paso.|
|pytest muestra IndentationError o SyntaxError<br>en un archivo de tests/aceptacion|El archivo no se copió completo desde el paquete.<br>Se reemplaza por el archivo del paquete del taller 9.|
|En las actividades 3 y 4, antes de que exista el<br>módulo nuevo, ruff check . muestra I001<br>Import block is un-sorted en<br>test_mecanica_*.py o en test_docente.py|Es normal: Ruff no reconoce como parte del<br>proyecto un módulo que todavía no existe. El aviso<br>desaparece cuando el agente crea el módulo. Nunca<br>se ejecuta ruff check --fix sobre la carpeta tests,<br>porque modificaría las pruebas.|
|En la actividad 4, POST /api/actividades<br>responde 422 en /docs después del ingreso del<br>docente|El cuerpo no cumple el contrato, por ejemplo<br>porque se dejó el ejemplo que propone /docs, que<br>tiene una sola pregunta. Se reemplaza por el cuerpo<br>del recuadro de la prueba en /docs.|
|El reporte de Render muestra 0 intentos<br>aunque el niño jugó|El servicio se suspendió por inactividad y, al<br>reactivarse, Render borró la base de datos. Se juega<br>de nuevo como niñoyse consulta el reporte en|



|Problema|Solución|
|---|---|
||seguida.|



## **12. Antes de entregar** 

Se verifica que se cumple lo siguiente: 

- ☐ Las seis actividades tienen su pull request fusionado, con las tres preguntas respondidas y el CI en verde. 

- ☐ Las pruebas de tests/aceptacion pasan sin haber sido modificadas, incluidas la nueva versión de test_actividades.py y la prueba de la mecánica propia. 

- ☐ specs/contrato-mecanica.md corresponde a la mecánica propia, y app/servicios/mecanica.py usa los nombres de ese contrato. 

- ☐ Ninguna contraseña ni clave aparece en el repositorio; .env.example tiene DOCENTE_CONTRASENA sin valor. 

- ☐ En Render, un niño entra con el código de la clase, elige alias y avatar, juega con la mecánica propia, y el docente ve su avance en el reporte. 

- ☐ README.md tiene las ocho secciones y la página de inicio muestra Versión 1.0.0. 

- ☐ prompts/taller-9-mvp.md tiene las seis secciones, y STATE.md y AGENTS.md están actualizados. 

- ☐ Existe la etiqueta v1.0 en GitHub. 

El PDF se entrega cuando todas las casillas estén marcadas. 

## **13. Evidencias que se entregan** 

Al terminar el taller se entrega, en la carpeta del taller 9 del Drive dispuesto por el instructor, un solo archivo PDF nombrado ApellidoNombreTaller9, por ejemplo PerezAnaTaller9. El PDF contiene todas las evidencias de la tabla, en ese orden. 

Cada evidencia se obtiene en el paso de la guía que muestra la marca **Evidencia N para el PDF** , y se pega en el documento de evidencias en ese momento. Cuando una evidencia se obtiene en varios momentos, la marca indica la parte, por ejemplo Evidencia 2 para el PDF, parte 1 de 4, y todas sus partes se pegan juntas bajo el mismo número. Al final solo se revisa que estén todas y se exporta el documento a PDF. 

|N.º|Evidencia|Qué debe mostrar|Condición que debe cumplir|
|---|---|---|---|
|1|Datos<br>iniciales|La dirección del repositorio, la dirección de<br>Render, el curso y la mecánica, escritos al<br>inicio del PDF|El curso y la mecánica<br>coinciden con los de<br>app/proyecto.py|
|2|Entrada del<br>niño|Pruebas en rojo, plan del agente, pruebas y<br>Ruff en verde, página de elección y /api/yo|La captura en rojo es<br>anterior a la implementación|
|3|Pantalla de<br>juego|Pruebas en rojo, plan del agente, pruebas y<br>Ruff en verde, retroalimentación y /jugar sin|/jugar no muestra<br>respuesta_correcta|



|N.º|Evidencia|Qué debe mostrar|Condición que debe cumplir|
|---|---|---|---|
|||respuestas||
|4|Regla de la<br>mecánica|Error de importación, plan del agente, pruebas<br>y Ruff en verde, mecánica en el juego y<br>/api/progreso|/api/progreso tiene la forma<br>del contrato propio|
|5|Acceso del<br>docente|Diff de test_actividades.py y error de<br>importación, plan del agente, pruebas y Ruff<br>en verde, respuestas 401 y 201 en /docs|Ninguna captura muestra la<br>contraseña|
|6|Reporte de<br>progreso|Pruebas en rojo, plan del agente, pruebas y<br>Ruff en verde, juego y reporte lado a lado|El reporte muestra los datos<br>del niño que jugó|
|7|Lecciones<br>aprendidas|Sección Lecciones aprendidas de AGENTS.md<br>en GitHub|Hay al menos una lección<br>nueva del taller 9|
|8|Recorrido de<br>aceptación|Tabla con una fila por historia y una captura<br>de Render por cada una|Todas las historias se<br>cumplen en la dirección<br>pública|
|9|Integración y<br>versión|Lista de pull requests fusionados y etiqueta<br>v1.0|Al menos los seis pull<br>requests de las actividades<br>aparecen como Merged|
|10|Extras<br>(opcional)|Extra funcionando en Render y su pull request<br>fusionado|El extra tiene su prueba y el<br>CI está en verde|



Las evidencias 7, 8 y 9 también deben poder comprobarse en el repositorio plataforma-ludica en GitHub y en la dirección de Render. 

#### **Sobre las capturas de pantalla** 

- Cada captura debe verse completa y legible. 

- En las capturas de GitHub y de Render debe verse el usuario o la dirección, para identificar que es un trabajo propio. 

- Debajo de cada captura se escribe una línea que explique qué muestra. 

- No se incluyen contraseñas reales, claves ni datos personales en ninguna captura. En Render no se captura la pestaña Environment, porque muestra SECRET_KEY y DOCENTE_CONTRASENA. 

## **Anexo A. Contratos de la mecánica** 

Estos contratos también están en el paquete del taller 9, en la carpeta specs/contratos-mecanica. En la actividad 3, paso 2, se copia el de la mecánica propia como specs/contrato-mecanica.md. Cada contrato fija los nombres que usa la prueba de la mecánica; las reglas, con sus valores, son las del anexo A de la guía del taller 8, copiadas en specs/respuestas-cliente.md, salvo Memoria de parejas, cuya regla actualizada está en A.6. 

### **A.1 Niveles** 

Las reglas, con sus valores, están en la sección Regla de la mecánica de specs/respuestas-cliente.md. Este contrato fija los nombres que usan la prueba tests/aceptacion/test_mecanica_niveles.py y el resto del código. 

#### **Modelos nuevos** 

Ninguno. Los niveles se calculan a partir de los intentos. 

**Funciones de app/servicios/mecanica.py** 

- niveles_abiertos(sesion, nino_id) -> list[int]: lista, en orden, de los valores de orden de las actividades abiertas para el niño. La actividad con el menor orden está siempre abierta. Cada actividad cuyo mejor intento del niño tenga 80 % o más abre la siguiente. Un nivel abierto no se vuelve a cerrar, porque se usa el mejor intento. 

- al_registrar_intento(sesion, nino_id) -> None: no hace nada. 

- progreso(sesion, nino_id) -> dict: devuelve {"niveles_abiertos": [1, 2]}. 

#### **Endpoint** 

GET /api/progreso responde 200 con el resultado de progreso para el niño de la sesión, o 401 sin sesión. 

#### **Pantallas** 

- /juego muestra todas las actividades. Las abiertas son enlaces; las cerradas se muestran sin enlace, con el texto «Nivel cerrado». 

- /juego/{id} de un nivel cerrado redirige a /juego con el código 303. 

- Al terminar una actividad, la pantalla indica si se abrió el nivel siguiente. 

### **A.2 Estrellas** 

Las reglas, con sus valores, están en la sección Regla de la mecánica de specs/respuestas-cliente.md. Este contrato fija los nombres que usan la prueba tests/aceptacion/test_mecanica_estrellas.py y el resto del código. 

#### **Modelos nuevos** 

Ninguno. Las estrellas se calculan a partir de los intentos. 

**Funciones de app/servicios/mecanica.py** 

- estrellas_por_intento(aciertos, total) -> int: 3 con 100 %, 2 de 70 % a 99 %, 1 con menos de 70 %. 

- estrellas_por_actividad(sesion, nino_id) -> dict[int, int]: para cada actividad que el niño ha jugado, su mejor resultado. La clave es el id de la actividad. 

- total_estrellas(sesion, nino_id) -> int: suma de las mejores estrellas de cada actividad. 

- al_registrar_intento(sesion, nino_id) -> None: no hace nada. 

- progreso(sesion, nino_id) -> dict: devuelve {"estrellas": {"1": 2}, "total": 2}. Las claves de estrellas son el id de la actividad como texto, porque JSON solo admite claves de texto. 

**Endpoint** 

GET /api/progreso responde 200 con el resultado de progreso para el niño de la sesión, o 401 sin sesión. 

#### **Pantallas** 

- /juego muestra el total de estrellas del niño y, junto a cada actividad, sus mejores estrellas con el símbolo ★. 

- Al terminar una actividad, la pantalla muestra las estrellas ganadas en ese intento. 

### **A.3 Misiones e insignias** 

Las reglas, con sus valores, están en la sección Regla de la mecánica de specs/respuestas-cliente.md. Este contrato fija los nombres que usan la prueba tests/aceptacion/test_mecanica_misiones.py y el resto del código. 

#### **Modelos nuevos en** **<mark>`app/modelos/__init__.py`</mark>** 

|Entidad|Campos|Reglas|
|---|---|---|
|Mision|id, nombre, historia|historia es opcional y vacía por defecto|
|InsigniaGanada|id, nino_id, mision_id|nino_id y mision_id son claves foráneas|



Además, Actividad recibe el campo opcional mision_id: int | None, clave foránea a Mision, con valor por defecto None. 

La carga inicial de app/datos_iniciales.py crea una misión con nombre e historia del curso propio y asigna a ella las 3 actividades. Como la base de datos local ya existe sin la columna mision_id, se elimina plataforma.db antes de iniciar el servidor. 

#### **Funciones de app/servicios/mecanica.py** 

- progreso_mision(sesion, nino_id, mision_id) -> tuple[int, int]: (actividades completadas, actividades de la misión). Una actividad está completada si el niño tiene al menos un intento con 60 % o más. 

- otorgar_insignias(sesion, nino_id) -> list[int]: guarda una InsigniaGanada por cada misión completa que el niño aún no tenga y devuelve los id de esas misiones. Si no hay insignias nuevas, devuelve una lista vacía. 

- insignias(sesion, nino_id) -> list[int]: id de las misiones cuyas insignias ganó el niño. 

- al_registrar_intento(sesion, nino_id) -> None: llama a otorgar_insignias. 

- progreso(sesion, nino_id) -> dict: devuelve {"misiones": [{"id": 1, "nombre": "...", "completadas": 2, "total": 3, "insignia": false}]}. 

#### **Endpoint** 

GET /api/progreso responde 200 con el resultado de progreso para el niño de la sesión, o 401 sin sesión. POST /api/intentos llama a al_registrar_intento después de guardar el intento. 

#### **Pantallas** 

- /juego muestra cada misión con su nombre, su historia, su progreso, por ejemplo «2 de 3 actividades», y la insignia si ya la ganó. Debajo de cada misión aparecen sus actividades. Las 

actividades sin misión, como las que crea el docente desde /docs, se muestran al final, bajo el título Otras actividades. 

- Al terminar una actividad, si se ganó una insignia, la pantalla lo anuncia. 

### **A.4 Memoria de parejas** 

Las reglas están en specs/respuestas-cliente.md, que para esta mecánica se reemplaza por la versión con la aclaración del cliente del paquete del taller 9. Este contrato fija los nombres que usan la prueba tests/aceptacion/test_mecanica_memoria.py y el resto del código. 

**Modelo nuevo en** **<mark>`app/modelos/__init__.py`</mark>** 

|Entidad|Campos|Reglas|
|---|---|---|
|FalloPareja|id, nino_id, pregunta_id, fallos|nino_id y pregunta_id son claves foráneas; fallos es|
|||un entero, 0 por defecto|



Hay como máximo un registro por niño y pregunta. 

#### **Funciones de app/servicios/mecanica.py** 

- fallos_de(sesion, nino_id, pregunta_id) -> int: fallos acumulados de la pareja para el niño; 0 si no hay registro. 

- registrar_fallo(sesion, nino_id, pregunta_id) -> int: suma 1 y devuelve el nuevo valor. 

- registrar_acierto_primer_intento(sesion, nino_id, pregunta_id) -> int: resta 1 sin bajar de 0 y devuelve el nuevo valor. 

- seleccionar_parejas(sesion, nino_id, actividad_id) -> list[int]: id de las preguntas del tablero. Primero todas las preguntas de la actividad, ordenadas por id. Después se repiten hasta 3 preguntas de la actividad con fallos mayores que 0, de la de más fallos a la de menos y, en empate, por id. 

- al_registrar_intento(sesion, nino_id) -> None: no hace nada. 

- progreso(sesion, nino_id) -> dict: devuelve {"fallos": {"7": 2}} con las parejas del niño que tienen fallos mayores que 0. La clave es el id de la pregunta como texto. 

#### **Endpoints** 

- GET /api/progreso: 200 con el resultado de progreso, o 401 sin sesión. 

- POST /api/memoria/resultado con {"pregunta_id": 7, "primer_intento": false}: si primer_intento es false registra un fallo; si es true registra un acierto al primer intento. Responde 200 con {"pregunta_id": 7, "fallos": 1}, 401 sin sesión o 404 si la pregunta no existe. 

- GET /api/actividades/{id}/tablero: 200 con {"parejas": [{"pregunta_id": 7, "enunciado": "...", "respuesta": "..."}]} en el orden de seleccionar_parejas, 401 sin sesión o 404 si la actividad no existe. 

#### **Pantalla /juego/{id}** 

- El tablero muestra boca abajo dos cartas por cada elemento de parejas: una con el enunciado y otra con la respuesta, mezcladas al azar. 

- El niño voltea dos cartas. Si son el enunciado y la respuesta de la misma pregunta, la pareja queda descubierta. Si no, las dos cartas se vuelven a ocultar y se envía un fallo para cada una de las dos preguntas involucradas. 

- Cuando se descubre una pareja cuyas cartas no han fallado en esa partida, se envía un acierto al primer intento. 

- Al descubrir todas las parejas se registra el intento con POST /api/intentos: aciertos es el número de parejas descubiertas al primer intento y total es el número de parejas del tablero. 

### **A.5 Racha diaria** 

Las reglas, con sus valores, están en la sección Regla de la mecánica de specs/respuestas-cliente.md. Este contrato fija los nombres que usan la prueba tests/aceptacion/test_mecanica_racha.py y el resto del código. 

#### **Modelos nuevos** 

Ninguno. La racha se calcula a partir de la fecha de los intentos, que se guarda en hora de Colombia. 

#### **Funciones de app/servicios/mecanica.py** 

- puntos_del_dia(dia_de_racha) -> int: 10 + 5 × (dia_de_racha − 1), con un máximo de 35. 

- estado_racha(sesion, nino_id, hoy) -> dict: devuelve {"racha_actual": 3, "racha_mas_larga": 3, "puntos": 45}. hoy es un objeto date. Se cuentan los días distintos con intentos, según fecha.date(). Cada día jugado suma los puntos de su posición en la racha de ese momento. La racha actual sigue viva si el último día jugado es hoy o ayer; si es anterior, la racha actual se muestra como 0 hasta que el niño vuelva a jugar, y al jugar vuelve a 1. 

- al_registrar_intento(sesion, nino_id) -> None: no hace nada. 

- progreso(sesion, nino_id) -> dict: devuelve estado_racha con la fecha de hoy en Colombia, que entrega hoy_colombia() de app/servicios/fechas.py; si esa función no existe, se agrega en ese archivo. 

#### **Endpoint** 

GET /api/progreso responde 200 con el resultado de progreso para el niño de la sesión, o 401 sin sesión. 

#### **Pantallas** 

- /juego muestra la racha actual, la racha más larga y los puntos del niño. 

- Al terminar una actividad, la pantalla muestra la racha actualizada. 

### **A.6 Aclaración del cliente para Memoria de parejas** 

La versión de la regla que aparece en el anexo A.4 de la guía del taller 8 pedía un tablero de 6 parejas tomadas de todo el curso. Esa forma no permite registrar el intento de una actividad, que es lo que usan el reporte del docente y el contrato de datos. El cliente aprobó la regla siguiente, en la que cada actividad es un tablero y las parejas falladas se repiten. Esta versión reemplaza a la del taller 8. 

- Cada pregunta es una pareja: el enunciado y la respuesta correcta son las dos cartas. Las opciones de la pregunta son la respuesta correcta y 2 distractores, como exige el contrato de datos; el tablero solo usa el enunciado y la respuesta correcta. 

- Cada actividad es un tablero. El tablero contiene las parejas de esa actividad: con el contenido inicial, 5 parejas, es decir, 10 cartas. 

- Cada pareja tiene un contador de fallos por niño. Suma 1 cada vez que se voltea una de sus cartas sin formar la pareja. Resta 1, sin bajar de 0, cada vez que se descubre al primer intento. 

- En la siguiente partida de la misma actividad, el tablero repite hasta 3 parejas con fallos: las de más fallos y, si hay empate, las que se crearon primero. Una pareja sin fallos no se repite. 

- Al terminar el tablero se registra un intento de la actividad: los aciertos son las parejas descubiertas al primer intento y el total es el número de parejas del tablero. 

## **Anexo B. Contenido del paquete del taller 9** 

El paquete paquete-taller9.zip está en la carpeta del taller 9 del Drive. Sus archivos se copian al repositorio en el paso que indica la tabla, nunca todos a la vez: una prueba copiada antes de tiempo deja en rojo el hook de pre-commit y bloquea los commits de la actividad en curso. 

|Archivo del paquete|Destino en el repositorio|Cuándo se copia|
|---|---|---|
|app/static/avatares, con 6 archivos .svg|app/static/avatares|Actividad 1, paso 3|
|tests/aceptacion/conftest.py|tests/aceptacion/conftest.py,<br>reemplazando el del taller 8|Actividad 1, paso 3|
|tests/aceptacion/test_ingreso_nino.py|tests/aceptacion|Actividad 1, paso 3|
|tests/aceptacion/test_juego.py|tests/aceptacion|Actividad 2, paso 2|
|specs/contratos-mecanica/contrato-<br>[mecánica].md, solo el propio|specs/contrato-mecanica.md|Actividad 3, paso 2|
|specs/respuestas-cliente/respuestas-<br>cliente-memoria-parejas.md, solo para<br>Memoria de parejas|specs/respuestas-cliente.md,<br>reemplazando el del taller 8|Actividad 3, paso 2|
|tests/aceptacion/test_mecanica_[mecá<br>nica].py, solo el propio|tests/aceptacion|Actividad 3, paso 3|
|tests/aceptacion/test_docente.py|tests/aceptacion|Actividad 4, paso 2|
|tests/aceptacion/test_actividades.py|tests/aceptacion/test_actividades<br>.py, reemplazando el del taller 8|Actividad 4, paso 2|
|tests/aceptacion/test_reporte.py|tests/aceptacion|Actividad 5, paso 2|
|prompts-taller-9.md|No se copia: contiene los prompts<br>de esta guía, para copiarlos sin<br>errores|Cuando se necesite|
|LEEME.md|No se copia: resume esta tabla|Antes de empezar|



Los archivos de tests/aceptacion no se reproducen en esta guía, porque al copiar código desde un PDF se pierde la sangría, y en Python los espacios al inicio de cada línea forman parte del código. Si el 

paquete no descarga, se intenta de nuevo desde otro navegador o se solicita a un compañero, y se verifica que la carpeta descomprimida tenga los archivos de esta tabla. 

