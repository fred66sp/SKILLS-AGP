# Hipótesis e instrumentación

Con un repro mínimo y rojo, el espacio de causas ya está acotado. Esta fase lo recorre sin anclarse en la primera idea: enumera varias explicaciones falsables, las ordena y diseña una sonda por predicción.

## Formular 3–5 hipótesis falsables

Genera entre tres y cinco explicaciones distintas antes de probar ninguna. Menos de tres invita a anclarse en la primera; más de cinco rara vez añade valor real.

Cada hipótesis debe poder falsarse con una observación o un cambio:

> «Si <X> es la causa, entonces <cambiar Y> hará desaparecer el fallo / <cambiar Z> lo empeorará.»

Descarta las que solo describen una zona («puede ser cosa del caché») o no admiten una predicción distingible. Si una hipótesis es vaga, afílala hasta que puedas decir qué observarías si fuera cierta y qué si no.

Ordena las hipótesis por probabilidad y **muestra la lista al usuario antes de probar**. Suelen saber de cambios recientes, datos o entornos que reordenan la lista al instante. No bloquees el trabajo esperando respuesta: si no contesta, sigue con tu orden.

## Elegir sondas

Cada sonda responde a una predicción concreta de una hipótesis. Si no sabes qué resultado confirmaría o falsaría la hipótesis, la sonda sobra.

Orden de preferencia:

1. **Depurador o REPL.** Un punto de interrupción en el lugar correcto suele valer más que diez líneas de log. Inspecciona el estado real en el momento del fallo.
2. **Logs dirigidos** en las fronteras que separan una hipótesis de otra. Registra la variable o el estado que cambia entre los casos.
3. **Nunca registres todo para filtrar luego.** Un volcado masivo añade ruido, ralentiza y puede filtrar secretos.

Cambia **una variable cada vez**: si alteras dos cosas y el fallo desaparece, no sabes cuál lo causó. Vuelve al bucle original después de cambiar una condición.

## Etiquetar la instrumentación

Todo log o marca de depuración lleva un prefijo único y reconocible, por ejemplo `[DEBUG-a4f2]`. Elige el identificador al empezar y úsalo en todos los logs de esa sesión.

Ventajas:

- La limpieza es un único grep del prefijo; ningún log sin etiquetar sobrevive escondido.
- Distingues a simple vista la instrumentación temporal del código real.
- Si trabajas con subagentes o en paralelo, cada sesión puede llevar su propio prefijo.

No uses mensajes genéricos como `console.log("aquí")`: se confunden con logs legítimos y se quedan en el diff.

## Tabla de trabajo

Mantén una tabla breve, en las notas o en la respuesta, para no perder el hilo:

| Hipótesis | Predicción | Sonda | Resultado |
|---|---|---|---|
| H1: la caché devuelve una entrada caducada | Limpiar la clave antes de la llamada hace desaparecer el fallo | Ejecutar el bucle con la clave borrada | Falsada: sigue fallando |
| H2: la normalización de fecha usa zona horaria local | Forzar UTC cambia el síntoma | Ejecutar con `TZ=UTC` | Confirmada |

Cuando una hipótesis se falsa, anota la evidencia y pasa a la siguiente. No parchees código «por si acaso» entre hipótesis: añades variables y pierdes la trazabilidad.

## Regresiones de rendimiento

En un problema de lentitud, los logs suelen ser la herramienta equivocada. El orden es medir, bisectar y solo después arreglar:

1. **Línea base:** mide el tiempo actual con un harness de tiempos, un perfilador o el plan de consulta. Fija el escenario y el entorno para que las medidas sean comparables.
2. **Localizar:** bisecta por etapas, por consultas o por versiones hasta aislar el tramo que consume el tiempo. Un bucle diferencial entre la versión rápida y la lenta también sirve.
3. **Confirmar la causa:** cambia una sola condición (índice, caché, tamaño de lote, número de llamadas) y vuelve a medir con el mismo harness.
4. **Arreglar y volver a medir:** el arreglo debe verse en la medida, no solo en la intuición.

Registra las cifras con su variación (por ejemplo, mediana de varias ejecuciones) y no compares medidas tomadas en condiciones distintas.

## Cuando ninguna hipótesis se confirma

Si todas se falsan, no es un fracaso: la evidencia ha estrechado el espacio. Vuelve a la Fase 4 con lo aprendido en las sondas, añade las hipótesis nuevas que sugieran los resultados y repite. Si tras varias vueltas el espacio no se estrecha, revisa el bucle: quizá la señal no está capturando el síntoma real o el repro minimizado perdió una condición necesaria.

Nunca sustituyas una hipótesis falsada por un cambio de código especulativo sin nueva predicción.
