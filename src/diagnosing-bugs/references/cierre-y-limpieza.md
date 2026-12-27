# Cierre y limpieza

La causa confirmada y el repro en verde no bastan para terminar. El cierre deja el defecto fijado con una prueba en el seam correcto, la instrumentación fuera del árbol y la evidencia escrita para quien venga después.

## Seam correcto

Un seam correcto es la frontera pública donde una prueba ejerce el **patrón real del defecto tal como ocurre en la llamada**. No es el punto más cómodo para escribir la prueba; es el punto donde el fallo se manifiesta de verdad.

- **Correcto:** una prueba de integración que reproduce la secuencia de dos llamadas que corrompía el estado; una prueba de la ruta HTTP que recibe el payload real; una prueba de la CLI con el fixture minimizado que falla.
- **Demasiado superficial:** una prueba unitaria de una función auxiliar cuando el defecto necesita dos llamadas encadenadas; un test de un solo llamador cuando el fallo aparece con varios; un mock que no reproduce la cadena que disparó el fallo.

Si la única prueba posible es superficial, no la escribas: daría falsa confianza y se rompería al refactorizar sin capturar el defecto. Que falte un seam es un hallazgo sobre la arquitectura; documéntalo en el cierre y, si procede, propón dónde debería estar para el siguiente cambio.

## Convertir el repro en prueba de regresión

Si existe un seam correcto, el orden es:

1. Lleva el repro minimizado a una prueba que falle en ese seam.
2. Ejecútala y mira el rojo. Si para forzar el rojo mutaste código o un fixture, compara contra una copia intacta para demostrar que la mutación se aplicó antes de fiarte del resultado.
3. Aplica el arreglo en la causa, no en el síntoma.
4. Mira la prueba pasar.
5. Vuelve a ejecutar el bucle original de la Fase 2 contra el escenario completo sin minimizar y comprueba que está verde.

El arreglo y la prueba de regresión se cierran con el runner del proyecto y la skill de verificación del lenguaje correspondiente (`go-testing-and-verification`, `typescript-testing-and-verification`, `javascript-testing-and-verification` o `python-testing-and-verification`).

## Lista de limpieza

Antes de declarar terminado, comprueba cada punto:

- [ ] El repro original ya no reproduce: el bucle de la Fase 2 está verde y lo has ejecutado.
- [ ] La prueba de regresión pasa en el seam correcto, o la ausencia de seam está documentada.
- [ ] Todos los logs con prefijo `[DEBUG-...]` están eliminados: un grep del prefijo no devuelve nada en el árbol de trabajo.
- [ ] Los cambios temporales de instrumentación, los datos de prueba añadidos al repositorio y los scripts desechables están borrados o movidos a un lugar marcado como depuración fuera del diff.
- [ ] No quedan secretos ni datos personales reales en el diff, en fixtures ni en la prueba de regresión.
- [ ] La hipótesis correcta está escrita en el commit o en el informe.
- [ ] Las pruebas del entorno afectado pasan con el runner del proyecto.

Si algún punto no se cumple, dilo en el cierre en lugar de dar la tarea por terminada.

## Informe de cierre

Cuando el encargo lo requiera, cierra con un informe breve que incluya:

- **Síntoma:** lo que describió la persona y en qué entorno.
- **Bucle:** el comando exacto, ya ejecutado, que antes estaba rojo y ahora está verde (sin secretos).
- **Repro minimizado:** qué elementos quedaron y por qué son necesarios.
- **Hipótesis correcta y evidencia:** qué predicción se cumplió y con qué observación.
- **Hipótesis descartadas:** una línea por cada una con la evidencia que las falsó.
- **Arreglo:** causa raíz y ficheros tocados.
- **Prueba de regresión:** seam elegido y resultado, o declaración de que no existe seam correcto.
- **Limpieza:** grep de la instrumentación, prototipos borrados.
- **Riesgo residual:** lo que no se ha verificado o queda pendiente.

No conviertas una conjetura en hecho en el informe: lo que no se observó se escribe como no verificado.

## Después del arreglo

Una vez cerrado, si el entorno tiene una skill o proceso para preguntar qué habría prevenido el defecto, ese es otro encargo. Este contrato no lo ejecuta por su cuenta; deja la causa y la evidencia listas para quien lo haga.
