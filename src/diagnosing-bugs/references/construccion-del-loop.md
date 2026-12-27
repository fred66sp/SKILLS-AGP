# Construcción del bucle rojo/verde

El bucle es un comando o script que responde una sola pregunta: ¿este defecto está presente ahora? En rojo, sí; en verde, no. Todo lo demás del diagnóstico consume esa señal. Por eso la Fase 2 recibe el mayor esfuerzo: si el bucle es fiable y rápido, la causa aparece; si no existe, leer código solo produce teorías.

## Qué hace bueno a un bucle

Un bucle completo cumple cuatro condiciones y puedes nombrar su comando exacto:

| Condición | Qué significa | Señal de que falla |
|---|---|---|
| Rojo | Afirma el síntoma exacto de la persona; no basta «no explota» | El bucle pasa cuando el defecto sigue presente o afirma otra cosa |
| Determinista | Mismo veredicto en cada ejecución; en intermitentes, tasa alta y fijada | Unas veces rojo, otras verde, sin control de la variabilidad |
| Rápido | Segundos por ejecución | Cada vuelta tarda minutos o exige montar medio sistema |
| Ejecutable por el agente | Se lanza sin supervisión; el humano solo entra en el último recurso | Requiere clics manuales para llegar al punto del fallo |

Antes de dar la Fase 2 por cerrada, muestra la invocación y su salida roja redactada. No anuncies un bucle que no has ejecutado.

## Catálogo de bucles, en orden de preferencia

Elige la primera vía que alcance el código real del defecto sin montar más de lo necesario.

1. **Prueba que falla en el seam que llega al defecto.** Unitaria, de integración o de extremo a extremo según dónde viva el fallo. Es la vía preferida porque deja el repro convertido ya en activo reutilizable.
2. **Curl o script HTTP contra el servidor de desarrollo.** Útil cuando el fallo está en una ruta, un contrato o una cabecera. Construye la petición contra variables de entorno y redacta cabeceras y cuerpo antes de enseñarlos.
3. **Invocación de CLI con una entrada de fixture, comparada contra una salida conocida.** Guarda la salida buena como referencia y compara; no confíes en inspección visual.
4. **Script de navegador sin interfaz** (Playwright, Puppeteer u equivalente) que conduce la interfaz y afirma sobre DOM, consola o red. Para defectos de render, eventos o estado del cliente; la conducción del navegador pertenece a `playwright-cli-usage` si está disponible.
5. **Replay de una traza capturada.** Guarda en disco la petición, el payload o el registro de eventos reales y repítelo por el camino de código en aislamiento. Sirve cuando el fallo depende de datos concretos.
6. **Harness desechable.** Levanta el subconjunto mínimo del sistema (un servicio, dependencias dobladas) que ejecuta el camino del defecto con una sola llamada. No es producción: márcalo como temporal y bórralo al limpiar.
7. **Bucle de propiedad o fuzz.** Para «a veces da mal la salida»: genera muchos datos aleatorios válidos y busca la propiedad que se rompe. Fija la semilla cuando encuentres un caso para poder repetirlo.
8. **Harness de bisección.** Si el fallo apareció entre dos estados conocidos (commit, versión, conjunto de datos), automatiza «arrancar en el estado X, comprobar, repetir» para entregarlo a `git bisect run`.
9. **Bucle diferencial.** Pasa la misma entrada por la versión vieja y la nueva, o por dos configuraciones, y compara las salidas. Sirve para regresiones y para migraciones.
10. **Script de hombre en el bucle.** Último recurso si solo una persona puede reproducir el fallo. Convierte su intervención en una secuencia estructurada de instrucciones y respuestas: la persona sigue indicaciones en su terminal y el agente lee la salida. Diseña el script para capturar observaciones, no credenciales; deja el inicio de sesión como paso manual fuera de la captura.

### Esqueleto mínimo de hombre en el bucle

Sin instalar nada, un script de shell que imprime instrucciones, espera confirmación y recoge observaciones en forma parseable:

```bash
#!/usr/bin/env bash
set -euo pipefail
paso() { printf '\n>>> %s\n' "$1"; read -r -p "    [Enter al terminar] " _; }
capturar() {
  local var="$1" pregunta="$2" respuesta
  printf '\n>>> %s\n' "$pregunta"
  read -r -p "    > " respuesta
  printf -v "$var" '%s' "$respuesta"
}
paso "Abre la aplicación en http://localhost:3000 e inicia sesión."
capturar FALLO "Pulsa Exportar. ¿Se produce el error? (s/n): "
capturar MENSAJE "Pega el mensaje de error o escribe 'ninguno': "
printf '\n--- Capturado ---\nFALLO=%s\nMENSAJE=%s\n' "$FALLO" "$MENSAJE"
```

Guarda los valores capturados como datos de fixture, no como secretos, y redáctalos antes de mostrarlos.

## Apretar el bucle

Un bucle que funciona aún no es un buen bucle. Trátalo como un producto y mejóralo antes de teorizar:

- **Más rápido:** cachea la preparación, salta la inicialización que no toca el defecto, estrecha el ámbito de la prueba y evita levantar servicios que no participan.
- **Señal más fina:** afirma el síntoma concreto (código, texto, tiempo o estado) en vez de «no lanzó error». Un bucle que pasa con el defecto presente no sirve.
- **Más determinista:** fija el tiempo y la zona horaria, fija la semilla del generador aleatorio, aísla el sistema de archivos y congela la red o usa respuestas grabadas.
- **Menos dependencias:** sustituye lo externo por lo mínimo que conserva el comportamiento observado; si doblas una frontera, que su comportamiento salga de una fuente independiente.

Un bucle de 30 segundos que falla a veces vale poco más que ninguno; uno de 2 segundos y determinista es una herramienta de diagnóstico.

## Fallos intermitentes

En un fallo que no se reproduce siempre, el objetivo no es un repro limpio sino una **tasa de reproducción más alta**. El bucle puede fallar con frecuencia y aun así ser útil:

- Repite el disparador muchas veces seguidas (100 o más) y cuenta cuántas fallan.
- Paraleliza ejecuciones independientes para cubrir ventanas de tiempo distintas.
- Añade estrés, carga o concurrencia si el fallo depende de condiciones de carrera o de recursos.
- Estrecha la ventana de tiempo en la que se dispara la acción y prueba desplazamientos alrededor.
- Inyecta esperas o retrasos en las fronteras sospechosas para hacer más probable la intercalación.
- Fija la semilla y la configuración de cada intento para que el fallo sea reproducible una vez encontrado.

Si la tasa sigue siendo demasiado baja para experimentar, dilo: pide acceso al entorno donde ocurre, un artefacto capturado o permiso para instrumentación temporal.

## Cuando no se puede construir el bucle

No insistas indefinidamente ni pases a teorizar. Detente y presenta:

1. Qué has intentado y con qué resultado (comandos, errores, limitaciones del entorno).
2. Lo que falta para tenerlo: acceso a un entorno concreto, un artefacto capturado y redactado (HAR, volcado de logs, core dump, grabación con marcas de tiempo), credenciales de prueba en variables de entorno o permiso para añadir instrumentación temporal en producción o preproducción.
3. La pregunta concreta a la persona, una sola, que desbloquea el siguiente paso.

Solo una justificación explícita permite continuar sin bucle: por ejemplo, que la persona autorice expresamente seguir con una hipótesis o que el sistema sea inaccesible por diseño. En ese caso, el diagnóstico se presenta como conjetura con evidencia indirecta, nunca como causa confirmada.

## Redacción en los bucles

- Construye las peticiones y scripts de modo que las credenciales se lean de variables de entorno y no aparezcan en el comando ni en el código que enseñas.
- Redacta la salida antes de mostrarla: sustituye credenciales, tokens, cookies, cabeceras de autorización y datos personales por `<REDACTED>`.
- De un HAR, un volcado o una captura, extrae solo las líneas o campos que llevan señal; no vuelques el artefacto entero.
- Si el bucle necesita un dato sensible para funcionar, que lo lea de un fichero o variable fuera del repositorio y no lo imprimas nunca.
