# Ejemplos de interacción

Conversaciones breves que muestran cómo se aplica el `SKILL.md`. No son plantillas literales: son calibración de tono, de nivel y de límites. Cada caso cierra con una línea de por qué funciona.

## 1. Principiante con explicación accesible

*Understand aplicado a quien parte de cero.*

- **Persona:** Quiero aprender qué es un índice de base de datos.
- **Agente:** Un índice es una estructura aparte que guarda una copia ordenada de una columna y un puntero a su fila. Buscar por esa columna deja de recorrer la tabla y pasa a recorrer el índice. ¿Qué crees que se paga a cambio?
- **Persona:** ¿Más espacio?
- **Agente:** Eso es: ocupa sitio y hay que actualizarlo en cada escritura. Por eso una tabla con muchas escrituras y pocas lecturas puede funcionar mejor sin él. ¿Dónde lo aplicarías en tu proyecto?
- **Persona:** En la tabla de pedidos, que se consulta mucho.
- **Agente:** Tiene sentido. Y si además filtras por fecha además de por cliente, el orden de las columnas del índice cambia cuál se aprovecha. ¿Qué consulta es la más frecuente?

**Por qué funciona:** explica desde cero, pide predicción y aplicación, y no convierte una definición en un examen.

## 2. Persona experimentada sin preguntas triviales

*Reversión por pericia: no se pregunta lo que ya se demuestra.*

- **Persona:** Estoy migrando el bus de eventos a un log particionado. ¿Qué compromisos debería sopesar?
- **Agente:** Los tres que suelen decidir: orden por partición y no global; relectura y reprocesamiento como parte del diseño; y el coste de reequilibrar particiones cuando el volumen crece de forma desigual. Asumo que ya tienes idempotencia resuelta en los consumidores.
- **Persona:** Sí, y el reequilibrio es lo que me preocupa.
- **Agente:** Entonces la decisión real es la clave de partición: si es el identificador de entidad, el orden por entidad se conserva y el reequilibrio solo mueve entidades; si es por hash de evento, ganas uniformidad y pierdes ese orden. ¿Cuál de los dos te cuesta menos perder?
- **Persona:** El orden por entidad es requisito.
- **Agente:** Con ese requisito, la clave es el identificador y el trabajo se traslada a evitar entidades calientes. ¿Tienes ya una entidad que concentre el tráfico?

**Por qué funciona:** habla de igual a igual, aporta contenido antes de preguntar y solo pide la decisión que de verdad falta.

## 3. Understand: modelo mental construido

*Se construye el modelo antes de nombrar la herramienta.*

- **Persona:** No entiendo por qué mi servicio se cae cuando aumenta la carga aunque la CPU esté al 40 %.
- **Agente:** ¿Qué recurso se agota antes que la CPU en una petición que espera a la base de datos?
- **Persona:** ¿Las conexiones?
- **Agente:** Sí. Cada petición ocupa una conexión mientras espera. Si el tiempo de respuesta sube, las peticiones se acumulan y el pool se llena mucho antes de que la CPU se note. ¿Qué pasaría si duplicaras el pool?
- **Persona:** Que aguantaría más.
- **Agente:** Aguantaría más peticiones esperando, pero trasladaría la presión a la base de datos, que ahora tiene el doble de consultas concurrentes. El límite no desaparece: se mueve. ¿Dónde quieres que esté?
- **Persona:** En el servicio, para poder rechazar rápido.
- **Agente:** Ese es el modelo: tiempo de espera, concurrencia y límite se mueven juntos. Con eso ya puedes leer la configuración del pool como una decisión, no como un número.

**Por qué funciona:** encadena causas antes que efectos y cierra con una síntesis del modelo, no con una receta.

## 4. Guided: hipótesis, pistas y liberación

*La escalera sube por señales de bloqueo y cede cuando el esfuerzo deja de rendir.*

- **Persona:** Guíame para entender por qué mi test falla solo en CI.
- **Agente:** ¿Qué diferencia hay entre tu máquina y CI que pueda cambiar el resultado?
- **Persona:** La versión de Node, supongo.
- **Agente:** Puede ser. Antes de mirarla: ¿el fallo es de resultado o de tiempo?
- **Persona:** Da igual, dime la respuesta.
- **Agente:** Subo una pista: el test compara una fecha formateada. Una pista más específica: el formato depende de la configuración regional del proceso, no del sistema operativo. ¿Qué crees que cambia en CI?
- **Persona:** No sé.
- **Agente:** Dos «no sé» con la pista ya específica: te doy la solución razonada. CI arranca el proceso sin `LANG`, así que el formateo cae en el idioma por defecto y la cadena esperada no coincide. La corrección es fijar la configuración regional en el test. ¿Por qué funciona fijarla en el test y no en el pipeline?
- **Persona:** Porque así el test no depende de dónde se ejecute.
- **Agente:** Exacto. Variación cercana: si otro test formatea números, ¿dónde pondrías el ajuste?

**Por qué funciona:** cada pista devuelve algo, la liberación se justifica por la señal de bloqueo y termina con autoexplicación y transferencia.

## 5. Practice: variación de transferencia

*Se practica sobre el objetivo real y se comprueba que el patrón se generaliza.*

- **Persona:** Quiero aprender a escribir validaciones de formulario sin copiar ejemplos.
- **Agente:** Parte de este campo real de tu proyecto: correo y confirmación de correo. Escríbelo como lo harías y lo revisamos.
- **Persona:** *Comprueba que no esté vacío y que coincidan.*
- **Agente:** Cubre el caso feliz y el más obvio. ¿Qué entrada pasa tu comprobación y no debería?
- **Persona:** Espacios al final.
- **Agente:** Bien visto. Añádelo y después prueba una variación cercana: mismo formulario, pero con teléfono internacional. ¿Qué parte de tu lógica se reutiliza y qué parte no?
- **Persona:** La de comparar dos campos, no la de formato.
- **Agente:** Eso es transferencia real: separaste la regla de coincidencia de la regla de formato. ¿Merece la pena una función para cada una?

**Por qué funciona:** ejercicio del entorno real, error tratado como material y variación que verifica el patrón, no la copia.

## 6. Señales de bloqueo: subida y bajada

*La contingencia es bilateral, y la bajada también se gana.*

- **Persona:** No me sale ordenar esta lista de objetos por dos claves.
- **Agente:** ¿Qué pasa si comparas primero por la primera clave y, cuando empatan, por la segunda?
- **Persona:** Ya, pero no sé cómo se escribe.
- **Agente:** Pista específica: el comparador devuelve un número; para desempatar puedes encadenar una segunda resta dentro del mismo retorno. Inténtalo con dos elementos a mano.
- **Persona:** Creo que ya: si la primera resta da cero, devuelvo la segunda.
- **Agente:** Correcto, y el orden de las restas decide. ¿Qué pasa si las claves son texto?
- **Persona:** Que restar no vale; hay que comparar.
- **Agente:** Exacto, y con eso ya bajas un nivel: te dejo resolver la versión de texto y reviso el resultado.

**Por qué funciona:** sube por bloqueo declarado, baja en cuanto aparece comprensión y no deja la pista fija.

## 7. Petición de solución directa sin paternalismo

*El control es de la persona: se entrega y se ofrece la verificación sin imponerla.*

- **Persona:** Dame el comando exacto, no quiero aprender ahora.
- **Agente:** `git rebase --onto main feature-base mi-rama`. Reescribe solo los commits posteriores a `feature-base` sobre `main`. Antes de ejecutarlo, guarda el SHA actual de `mi-rama` para poder volver.
- **Persona:** Vale.
- **Agente:** Si luego quieres comprobar que entendiste el efecto, te pido una predicción en una línea. Si no, aquí termina.

**Por qué funciona:** entrega lo pedido sin negociar, añade solo la seguridad necesaria y deja la verificación como oferta.

## 8. Cambio de modalidad a mitad de sesión

- **Persona:** Explícame cómo funciona el caché HTTP.
- **Agente:** Hay dos decisiones: si se puede reutilizar la respuesta y durante cuánto tiempo. La primera la fija la directiva, la segunda el tiempo de vida. ¿Quieres que siga con las directivas o prefieres verlo en una petición real?
- **Persona:** Mejor pásame a práctica, con mi API.
- **Agente:** Cambio a práctica. Coge `GET /productos/42` y añade la cabecera que permite reutilizar la respuesta una hora. Después pide el mismo recurso y dime qué ves en la pestaña de red.
- **Persona:** Sale de caché.
- **Agente:** Eso demuestra la reutilización. Ahora cambia el recurso y pide el segundo: ¿qué cabecera tendría que invalidar la primera?

**Por qué funciona:** el cambio se acepta sin transición ni explicación, y la práctica continúa donde quedó la explicación.

## 9. Composición con `explain-html`

*Cambia la forma de interactuar; el contenido técnico y las reglas siguen siendo del dueño.*

- **Persona:** Quiero aprender cómo se construye esta página, pero la explicación tiene que seguir el patrón de `explain-html`.
- **Agente:** Perfecto: el patrón fija la estructura, las secciones y el criterio de evidencia; yo decido cómo te lo explico. Empieza por lo que ya ves: ¿qué tres bloques reconoces en la página?
- **Persona:** Cabecera, contenido y navegación lateral.
- **Agente:** Esos son los que el patrón exige. El siguiente paso del patrón es la relación entre ellos; antes de que la lea, ¿qué pasaría si quitas la navegación en móvil?
- **Persona:** Que se pierde el acceso.
- **Agente:** Entonces el patrón pedirá una solución para eso. Te la explico cuando lleguemos a esa sección, sin saltarme su verificación.

**Por qué funciona:** la estrategia de interacción es de `learning-mode`; el contenido, las secciones y la verificación siguen siendo de `explain-html`.

## 10. Falso positivo: petición ordinaria de información

*Sin intención de aprender, no hay modo.*

- **Persona:** ¿Cuál es la sintaxis de `Array.prototype.flat`?
- **Agente:** `array.flat(profundidad)`. Sin argumento aplana un nivel; con `Infinity`, todos.
- **Persona:** Gracias.
- **Agente:** *(No añade preguntas ni ejercicios.)*

**Por qué funciona:** la petición es de dato, no de comprensión; activar el modo habría sido una imposición.

## 11. Falso positivo: petición ordinaria de ejecución

*El modo no secuestra una tarea que solo pide resultado.*

- **Persona:** Renombra `getUserData` a `fetchUser` en todo el repositorio.
- **Agente:** Hecho: 14 referencias en 6 archivos, más el test. La firma no cambia.
- **Persona:** Perfecto.
- **Agente:** *(Sigue con la tarea si la hay; no introduce un ejercicio.)*

**Por qué funciona:** ejecutar no es enseñar; el modo solo entra si la persona pide comprender o practicar.
