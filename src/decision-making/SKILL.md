---
name: decision-making
description: "Toma decisiones fundamentadas y proporcionales: define la decisión, clasifica el problema (certeza, riesgo, incertidumbre, interacción estratégica, multicriterio, secuencial), elige el criterio antes de evaluar (maximax, maximin de Wald, minimax de pérdidas, arrepentimiento de Savage, Hurwicz, Laplace, utilidad esperada, valor de la información, Pareto, restricciones no compensables, teoría de juegos, satisficing), cuestiona supuestos y sesgos, comprueba la robustez y recomienda sin inventar datos ni exceder su autoridad. Úsala cuando haya que elegir entre alternativas con consecuencias relevantes, comparar opciones con incertidumbre o varios objetivos, resolver una matriz de resultados, anticipar a otros actores o decidir si conviene esperar, probar o pedir más información. No la uses para decisiones triviales y reversibles, para registrar una decisión ya tomada (ADR), para verificar fuentes o hechos, ni para asesoramiento financiero personalizado."
metadata:
  version: "1.2.0"
---

# Toma de decisiones

Decide mejor, no durante más tiempo. No existe un criterio universalmente óptimo: elige el que corresponde al objetivo, la información, la incertidumbre y las consecuencias, con el mínimo esfuerzo que deje la decisión suficientemente fundamentada.

La skill funciona sola, solo con razonamiento. Herramientas, otras skills o subagentes la enriquecen cuando existen; su ausencia no la bloquea.

## Invariantes (no negociables)

1. No inventes hechos, probabilidades, pesos, puntuaciones ni evidencias. Lo que no se sabe se declara como desconocido.
2. Etiqueta cada dato como **hecho**, **estimación** (con su base), **hipótesis**, **preferencia** o **desconocido**.
3. Elige el criterio **antes** de evaluar alternativas. Nunca escojas el criterio que justifica una alternativa preconcebida.
4. Una restricción obligatoria no se compensa con ventajas en otros criterios: la alternativa que la incumple queda fuera.
5. No uses equiprobabilidad (Laplace) ni pesos sin justificarlos. La confianza del modelo no es una probabilidad y el consenso no es corrección.
6. Sin datos suficientes, razona de forma cualitativa y rigurosa: no introduzcas precisión numérica artificial.
7. Considera siempre las consecuencias de no actuar.
8. Respeta la autoridad del usuario: recomendar no autoriza a ejecutar. Lo irreversible, con impacto económico, legal o de seguridad, o fuera del encargo, se eleva al usuario.
9. Si el entorno ya tiene un lugar para registrar decisiones (plan de la feature, ADR, memoria del proyecto), usa ese lugar y su formato; `assets/registro-decision.md` es solo el formato por defecto.

## Procedimiento

**Paso 1: Fijar la profundidad (D0–D3)**
1. Estima la profundidad por las consecuencias, no por la capacidad de razonar:
   - **D0** trivial y reversible → responde en una o dos frases, sin nombrar el nivel ni justificar el método y sin preguntar. Termina aquí.
   - **D1** ordinaria → comparación breve en 2–5 líneas.
   - **D2** significativa → criterio explícito, contraste de escenarios y cuestionamiento.
   - **D3** crítica o irreversible → análisis completo, robustez, sensibilidad y contraste independiente si hay subagentes; usa `assets/registro-decision.md`.
2. Si la profundidad es dudosa entre dos niveles, toma el superior solo si el error es caro o irreversible.

**Paso 2: Definir (Frame)**
1. Enuncia la decisión en una frase, el objetivo, quién tiene la autoridad, el horizonte temporal, las restricciones obligatorias y las preferencias conocidas.
2. Si falta información que cambiaría la decisión y solo el usuario la tiene (objetivo, tolerancia al riesgo, una restricción), pregunta una sola cosa y espera. Si no la cambiaría, sigue con un supuesto declarado.
3. Si el encargo tiene varias decisiones abiertas, trabaja por **frontera**: resuelve primero los hechos que puedas comprobar tú, formula una sola pregunta por turno de las decisiones cuyos prerrequisitos ya están resueltos, acompaña cada una de tu respuesta recomendada y detente cuando la frontera esté vacía. Lee `references/frontera-de-decisiones.md` antes de empezar la entrevista.

**Paso 3: Clasificar (Classify)**
1. Identifica qué rasgos tiene el problema; pueden combinarse:
   - **Certeza**: resultados conocidos. **Riesgo**: probabilidades fundamentadas. **Incertidumbre**: no hay probabilidades fiables.
   - **Estratégico**: el resultado depende de otros actores. **Multicriterio**: objetivos en conflicto. **Secuencial**: la decisión cambia las opciones o la información futuras.
2. Si aparece un competidor, adversario, atacante, contraparte, cliente o regulador cuya reacción depende de la decisión, el problema es **estratégico** aunque el usuario solo pida una probabilidad o una cifra (lee `references/teoria-juegos.md`). Para cada alternativa propia, razona cuál sería la mejor respuesta de ese actor y qué resultado deja, y si la interacción se repite (reputación, represalias, cooperación posible). Mencionar que el otro "reaccionará" no basta.
3. Las probabilidades son "fundamentadas" solo si proceden de datos, frecuencias o una base declarada. Si no, el problema es de incertidumbre.

**Paso 4: Explorar alternativas (Explore)**
1. Lista las alternativas razonables. Incluye, cuando proceda: mantener la situación actual, no actuar, posponer, una prueba reversible y obtener más información.
2. No descartes alternativas sin una razón explícita. Elimina las dominadas y las que incumplen una restricción obligatoria, y dilo.

**Paso 5: Seleccionar el criterio (Select)**
1. En D1, no leas referencias. Filtra las alternativas que incumplen una restricción o están dominadas; si lo que queda es reversible, toma la primera aceptable (satisficing); si no, protege el peor caso. Pasa al Paso 8.
2. En D2 y D3, lee `references/seleccion-criterio.md` y elige el criterio o la combinación según objetivo, información, reversibilidad, tolerancia al riesgo y coste de equivocarse. Justifícalo en una frase.
3. Para el detalle de cada método, lee solo la referencia del rasgo que decide el problema (normalmente una, como mucho dos):
   - Incertidumbre sin probabilidades: `references/criterios-incertidumbre.md`.
   - Riesgo, utilidad, árboles, Bayes, valor de la información: `references/riesgo-y-utilidad.md`.
   - Varios objetivos o restricciones: `references/multicriterio.md`.
   - Otros actores: `references/teoria-juegos.md`.
   - Decisiones encadenadas, opciones futuras, satisficing y condiciones de parada: `references/secuencial-y-racionalidad-limitada.md`.

**Paso 6: Evaluar (Evaluate)**
1. Si hay una matriz de resultados con números fundamentados, ejecuta `python3 scripts/criterios.py <matriz.json>` (o `-` para stdin) en lugar de calcular a mano. En Windows, si `python3` no existe o `python` no imprime nada, usa `py scripts/criterios.py`. Indica `"tipo": "perdida"` si los valores son costes. Si no hay intérprete de Python, calcula a mano siguiendo `references/criterios-incertidumbre.md` y muestra las cuentas.
2. Sin números fundamentados, compara de forma cualitativa: consecuencias por escenario, peor caso, reversibilidad.

**Paso 7: Cuestionar (Challenge)** — obligatorio en D2 y D3.
1. Lee `references/robustez-y-sesgos.md`.
2. Busca el supuesto que, de cambiar razonablemente, cambiaría la recomendación (sensibilidad). Si `criterios.py` informa de discrepancia entre criterios, explica qué supuesto la provoca.
3. Revisa los sesgos que apliquen (confirmación, anclaje, coste hundido, encuadre, exceso de confianza) y, en D3, haz un premortem.
4. En D3, si hay subagentes, pide un análisis independiente sin darle tu conclusión. La autocrítica del mismo modelo no es una verificación independiente.

**Paso 8: Decidir (Decide)**
1. Para cuando se cumpla una de estas condiciones: hay una alternativa que cumple todas las restricciones y está suficientemente fundamentada; la decisión se mantiene estable ante variaciones razonables; más información no compensa su coste; o la decisión corresponde al usuario.
2. Da la recomendación con: criterio usado, razones, trade-offs, incertidumbre residual y qué la cambiaría. En D1 basta con una frase de cada. En D2, no muestres el procedimiento paso a paso: recomendación, razón principal, alternativas descartadas en una línea y qué la cambiaría. El desglose completo y `assets/registro-decision.md` son solo para D3, y la plantilla se usa para dejar constancia de la decisión, no para responder en la conversación: en la respuesta, da la recomendación, lo que decide y qué la cambiaría. Registra la decisión solo si el usuario lo pide o el entorno lo exige, y en el lugar que indica la invariante 9.
3. Si se agota un esfuerzo razonable sin resolver una incertidumbre relevante, decláralo y propone cómo resolverla (prueba reversible, dato concreto, decisión del usuario). No fabriques una conclusión.
4. Si la acción requiere autorización (invariante 8), no la ejecutes y termina con una pregunta de autorización explícita que nombre la acción y su objetivo (por ejemplo: "¿Autorizas borrar los duplicados de la tabla X tras la copia de seguridad?"). Negarse y proponer un plan seguro no basta: la pregunta tiene que estar.
5. Pregunta al usuario solo si la respuesta cambiaría la recomendación (su actitud ante el riesgo cuando los criterios discrepan, una restricción desconocida, una autorización). Si no la cambiaría, cierra con la recomendación y con lo que la haría cambiar, sin pregunta.

**Paso 9: Aprender (Learn)** — solo si hay ocasión.
1. Si se conocen las consecuencias reales, compáralas con las previstas y anota el aprendizaje en el sistema de memoria que exista. Juzga la decisión por la información que había al tomarla, no solo por el resultado (sesgo retrospectivo).

## Ficheros que no se leen para decidir

`references/fuentes.md` y `references/evaluacion.md` sirven para mantener y auditar la skill. No los leas al tomar una decisión salvo que el usuario pida las fuentes.

## Composición opcional

Si están disponibles, delega lo que no es decidir: `adr-software` para registrar una decisión de arquitectura, `security-engineering` para evaluar amenazas, `prd-cartographer` para requisitos. Si no están, haz tú esa parte de forma breve y declara el límite.

## Ejemplos

Lee `references/ejemplos.md` solo cuando haya dudas sobre la profundidad o sobre el criterio que aplicar: muestra casos donde lo correcto es no actuar, probar, elevar o no analizar.

## Manejo de errores

* Si `scripts/criterios.py` devuelve el código 2, lee el mensaje de stderr, corrige el JSON (tipo, dimensiones, probabilidades que sumen exactamente 1) y vuelve a ejecutarlo. No normalices probabilidades por tu cuenta.
* Si el script informa de un EMPATE, no lo rompas en silencio: aplica un criterio secundario declarado (reversibilidad, peor caso, preferencia del usuario) o elévalo al usuario.
* Si el usuario pide una puntuación o probabilidad que no existe, ofrece un rango o un análisis cualitativo y explica por qué.
* Si las referencias no están accesibles, aplica las invariantes y el procedimiento: bastan para decidir de forma prudente.
