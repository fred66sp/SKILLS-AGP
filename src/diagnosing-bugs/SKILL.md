---
name: diagnosing-bugs
description: "Diagnostica defectos difíciles y regresiones de rendimiento con un bucle rojo/verde: primero construye y ajusta una señal reproducible que falle con el síntoma exacto; luego reproduce, minimiza, ordena 3–5 hipótesis falsables, instrumenta cambiando una variable cada vez y corrige con una prueba de regresión en un seam correcto. Úsala cuando el usuario pida diagnosticar o depurar, o cuando algo esté roto, falle, lance un error, se comporte mal de forma intermitente o sea más lento que antes, o al buscar la causa raíz de un fallo con síntoma concreto. No la uses para preguntas rápidas sin diagnóstico, auditorías de rendimiento sin síntoma, seguridad ofensiva ni implementar una feature test-first; no sustituye a software-testing, a las skills de verificación por lenguaje ni a security-engineering."
metadata:
  version: "0.1.0"
---

# Diagnóstico de defectos

Un defecto difícil no se resuelve mirando código: se resuelve con una señal que falle y vuelva a pasar. El bucle rojo/verde es la skill; el resto —minimizar, hipotetizar, instrumentar y arreglar— es mecánico una vez que existe esa señal. Sin bucle no hay diagnóstico, hay una suposición.

## Invariantes (no negociables)

1. **Redacta antes de mostrar.** Todo comando, salida o artefacto que presentes lleva los secretos sustituidos por `<REDACTED>`: credenciales, tokens, cookies, cabeceras de autorización y datos personales. Construye los bucles contra variables de entorno para que la credencial viva en el entorno y no en lo que enseñas. De un artefacto capturado (HAR, volcado de logs, core dump) cita solo las líneas que llevan señal. Si la salida redactada no basta para diagnosticar, dilo y pide lo que falte; nunca pidas un secreto en claro.
2. **Primero el bucle rojo/verde.** No formules hipótesis, no leas código para construir una teoría y no toques el arreglo hasta tener un comando nombrado, ejecutado al menos una vez, que falle con el síntoma exacto del usuario y pueda volverse verde al corregir.
3. **Sin bucle no se avanza.** Si no puedes construir el bucle, paras y lo dices. La única excepción es una justificación explícita: haber agotado las vías de construcción y declarar qué falta (acceso al entorno, artefacto capturado redactado o permiso para instrumentación temporal). Prohibido improvisar una teoría y presentarla como diagnóstico.
4. **Reproduce el fallo del usuario, no otro vecino.** Un fallo distinto que aparece de camino no es el encargo; se anota y se sigue con el síntoma declarado.
5. **3–5 hipótesis falsables y ordenadas antes de probar.** Cada una declara qué predicción la haría falsa. Si no puedes enunciar la predicción, no es hipótesis: descártala o afílala.
6. **Una variable por sonda.** Cada prueba instrumental cambia una sola cosa y responde a una predicción concreta. Los logs de depuración llevan un prefijo único, por ejemplo `[DEBUG-a4f2]`, para que la limpieza sea un solo grep.
7. **Prueba de regresión antes del arreglo, solo en un seam correcto.** Un seam correcto ejerce el patrón real del defecto tal como ocurre en la llamada. Si solo hay un seam superficial, no escribas una prueba que dé falsa confianza: la ausencia de seam es un hallazgo que se documenta.
8. **No hay cierre sin limpieza.** El repro original deja de reproducirse, la instrumentación desaparece y los prototipos desechables se borran o se marcan como depuración. La hipótesis correcta se escribe en el commit o en el informe.

## Procedimiento

**Fase 1: Redactar y preparar**
1. Antes de ejecutar nada que vayas a mostrar, identifica qué salida puede contener secretos y cómo evitarlos: variables de entorno, ficheros de credenciales fuera del repositorio y filtros de líneas.
2. Anota el síntoma exacto que describe la persona: qué esperaba, qué obtuvo, en qué entorno y con qué pasos. Es la vara con la que se juzgará el bucle.
3. Si la salida o el artefacto necesario no se puede obtener redactado, dilo antes de pedirlo.

**Fase 2: Construir el bucle rojo/verde**
1. Lee `references/construccion-del-loop.md` antes de construirlo. Elige la vía más barata que alcance el código real del defecto, por este orden aproximado: prueba que falla en el seam adecuado, script curl/HTTP contra un servidor de desarrollo, invocación de CLI con una entrada de fixture comparada contra una salida conocida, script de navegador sin interfaz que compruebe DOM, consola o red, replay de una traza capturada, harness desechable con el subconjunto mínimo del sistema, bucle de propiedad o fuzz, harness para `git bisect run`, bucle diferencial entre versión vieja y nueva y, como último recurso, un script hombre-en-el-bucle que guíe a la persona con preguntas estructuradas.
2. Aprieta el bucle como si fuera un producto: que sea **rojo**, es decir, que afirme el síntoma exacto del usuario y no solo «no lanza error»; **determinista**, con el mismo veredicto en cada ejecución; **rápido**, de segundos, no de minutos; y **ejecutable por el agente** sin intervención humana salvo el último recurso.
3. Para un fallo intermitente, no persigas un repro limpio: sube la tasa de reproducción hasta que sea depurable (repite el disparador muchas veces, paraleliza, añade estrés, estrecha ventanas de tiempo o inyecta esperas). Un fallo al 50 % se diagnostica; uno al 1 %, no.
4. Si el sistema no permite construir el bucle, para y presenta la lista de intentos y lo que necesitas: acceso al entorno que reproduce, un artefacto capturado y redactado (HAR, volcado de logs, core dump, grabación con marcas de tiempo) o permiso para añadir instrumentación temporal.
5. **Criterio de salida:** existe un comando nombrado, ya ejecutado al menos una vez, con su invocación y su salida roja redactada delante. Si te sorprendes leyendo código para formar una teoría antes de tener ese comando, detente: esa es la falla que esta skill evita.

**Fase 3: Reproducir y minimizar**
1. Ejecuta el bucle y comprueba que el fallo es el que describió la persona, que se repite en varias ejecuciones (o a una tasa suficiente en fallos intermitentes) y que has capturado el síntoma exacto: mensaje, salida incorrecta o tiempo.
2. Recorta el escenario hasta el mínimo que sigue en rojo: quita entradas, llamadas, configuración, datos y pasos de uno en uno, reejecutando el bucle después de cada corte. Conserva solo lo que sostiene el fallo.
3. **Criterio de salida:** cada elemento que queda es necesario; quitar cualquiera pone el bucle en verde. No pases a teorizar sin haber reproducido y minimizado.

**Fase 4: Formular hipótesis**
1. Lee `references/hipotesis-e-instrumentacion.md` antes de enumerarlas.
2. Genera entre 3 y 5 hipótesis ordenadas por probabilidad antes de probar ninguna: la primera idea plausible ancla el razonamiento y esconde alternativas.
3. Cada hipótesis se escribe de forma falsable: «Si <X> es la causa, entonces <cambiar Y> hará desaparecer el fallo; <cambiar Z> lo empeorará». Si no admite predicción, descártala.
4. Muestra la lista ordenada al usuario antes de probar; su conocimiento del dominio puede reordenarla o descartar alguna. Si no responde, continúa con tu orden.

**Fase 5: Instrumentar**
1. Cada sonda responde a una predicción de la fase anterior y cambia una sola variable.
2. Prefiere el depurador o la inspección REPL si el entorno lo permite; después, logs dirigidos en las fronteras que distinguen hipótesis. No registres todo para filtrar después.
3. Etiqueta cada log de depuración con un prefijo único, por ejemplo `[DEBUG-a4f2]`. La limpieza final será un único grep de ese prefijo.
4. En una regresión de rendimiento los logs suelen ser la herramienta equivocada: primero mide una línea base (harness de tiempos, perfilador, plan de consulta) y después bisecta. Medir antes de arreglar.
5. Si una hipótesis queda falsada, anótalo y pasa a la siguiente con la evidencia nueva; no cambies código al azar.

**Fase 6: Corregir, probar y limpiar**
1. Lee `references/cierre-y-limpieza.md` antes de cerrar.
2. Si hay un seam correcto, convierte el repro minimizado en una prueba que falle en ese seam **antes del arreglo**. Si la pusiste en rojo mutando código o un fixture, compara contra una copia intacta para demostrar que la mutación se aplicó. Aplica el arreglo, mira la prueba pasar y vuelve a ejecutar el bucle de la Fase 2 contra el escenario original sin minimizar.
3. Si no hay seam correcto, decláralo como hallazgo: la arquitectura impide fijar el defecto. No inventes una prueba superficial.
4. Completa la limpieza: repro original en verde, prueba de regresión pasando (o hueco documentado), todos los `[DEBUG-...]` eliminados con un grep, prototipos desechables borrados o movidos a un lugar de depuración marcado y la hipótesis correcta escrita en el commit o en el informe.

## Precedencia y composición

- `software-testing` posee el método de prueba, el diseño de casos y el informe de ronda. Esta skill posee el diagnóstico de un defecto concreto con síntoma conocido; si el encargo es planificar pruebas, diseñar casos o cerrar un informe, usa `software-testing`.
- Las skills de verificación por lenguaje poseen el runner y la puerta de su lenguaje: `go-testing-and-verification`, `typescript-testing-and-verification`, `javascript-testing-and-verification` y `python-testing-and-verification`. El arreglo y la prueba de regresión se cierran con el runner del proyecto y la skill que corresponda.
- `security-engineering` posee el modelado de amenazas, la revisión de seguridad y las pruebas ofensivas. Si el defecto apunta a una vulnerabilidad, se deriva a ese contrato; las invariantes de redacción y de evidencia siguen aplicando aquí.
- `playwright-cli-usage` conduce el navegador cuando el bucle necesita interfaz; esta skill decide qué observar.
- `document-redactor` posee la prosa si el diagnóstico se publica como informe; aquí se decide el contenido.

## Manejo de errores

- **Bucle imposible de construir:** no pases a hipótesis. Lista lo intentado, lo que falta y pide acceso, artefacto redactado o permiso de instrumentación temporal. Solo una justificación explícita permite seguir sin bucle.
- **Salida redactada insuficiente:** dilo y pide un dato o artefacto concreto; nunca solicites pegar secretos sin redactar.
- **Fallo intermitente:** sube la tasa de reproducción antes de teorizar; si no alcanza una tasa depurable, decláralo y pide acceso o instrumentación.
- **Todas las hipótesis falsadas:** vuelve a la Fase 4 con la evidencia nueva; no parchees por intuición.
- **Sin seam correcto:** documéntalo como hallazgo y no añadas una prueba que no replica el defecto.
- **Instrumentación olvidada:** antes de cerrar, ejecuta el grep del prefijo `[DEBUG-...]` y no declares terminado mientras devuelva algo.

## Referencias

- `references/construccion-del-loop.md` — catálogo de bucles, cómo apretarlos, fallos intermitentes y qué pedir cuando no hay bucle.
- `references/hipotesis-e-instrumentacion.md` — cómo ordenar y falsar hipótesis, elegir sondas, etiquetar logs y medir rendimiento.
- `references/cierre-y-limpieza.md` — seam correcto, prueba de regresión, lista de limpieza y formato del informe de cierre.
