# Decisiones multicriterio

Varios objetivos que pueden entrar en conflicto (coste, plazo, riesgo, calidad, mantenibilidad...).

## Procedimiento

1. **Separa restricciones de criterios.** Una restricción obligatoria (legal, de seguridad, presupuesto máximo, requisito del usuario) es un filtro: lo que la incumple queda fuera, sea cual sea su ventaja en lo demás. Un criterio admite compensación.
2. **Dominancia de Pareto.** A domina a B si es igual o mejor en todos los criterios y mejor en alguno. Elimina las dominadas; las que quedan forman el frente de Pareto. A menudo, con eso ya basta para decidir.
3. **Matriz de decisión.** Alternativas × criterios, con valores en sus unidades reales o en escala ordinal (mejor/igual/peor). Usa `assets/matriz-decision.md`. Marca cada celda como hecho o estimación.
4. **Trade-offs explícitos.** Entre alternativas no dominadas, enuncia qué se gana y qué se pierde: "B cuesta un 20 % más y reduce el riesgo de caída a la mitad". Esto suele ser más útil que un número agregado.
5. **Ponderación (solo si procede).** Suma ponderada solo si los pesos los da o confirma el usuario y los criterios están normalizados a una escala común. Si los pesos son tuyos, decláralos como supuesto y prueba si la elección cambia al variarlos (sensibilidad).

## Errores que evitar

- Pesos arbitrarios presentados como objetivos.
- Sumar puntuaciones ordinales como si fueran cantidades.
- Compensar el incumplimiento de una restricción con ventajas en otros criterios.
- Contar dos veces el mismo efecto con dos criterios que miden lo mismo.

## Fuentes

Keeney y Raiffa, *Decisions with Multiple Objectives* (1976).
