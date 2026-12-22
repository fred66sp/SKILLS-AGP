# Selección del criterio

Elige el criterio **antes** de mirar qué alternativa sale ganadora. Las correspondencias son orientativas, no reglas automáticas.

## Preguntas de selección (en este orden)

1. **¿Hay una restricción obligatoria?** Filtra primero: lo que la incumple queda fuera, sin compensación.
2. **¿Hay alternativas dominadas?** Elimínalas: ningún criterio razonable las elige.
3. **¿Cuánto cuesta equivocarse y es reversible?**
   - Barato y reversible → satisficing o una prueba reversible. No optimices.
   - Caro o irreversible → robustez: maximin, minimax de pérdidas o arrepentimiento minimax, más escenarios y preservación de opciones.
4. **¿Hay probabilidades fundamentadas?**
   - Sí → utilidad esperada (o valor esperado si las consecuencias son pequeñas respecto al patrimonio o la capacidad de absorber pérdidas, y la decisión se repite).
   - No → criterios de incertidumbre. Elige según la actitud ante el riesgo **declarada por el usuario o por el contexto**, no la tuya.
   - Parcialmente (rangos) → calcula con los extremos del rango y comprueba si la recomendación cambia.
5. **¿Depende el resultado de lo que hagan otros?** → teoría de juegos. Antes de suponer suma cero, comprueba si hay intereses compartidos.
6. **¿Hay varios objetivos?** → Pareto y luego trade-offs explícitos. Pesos solo si el usuario los da o los confirma.
7. **¿Falta información y obtenerla es posible?** → estima el valor de la información. Si supera su coste y el retraso es asumible, obtenla antes de decidir.
8. **¿La decisión abre o cierra decisiones futuras?** → trátala como secuencial: compara también las opciones que preserva cada alternativa.

## Tabla orientativa

| Situación | Criterio candidato | Cuidado con |
|---|---|---|
| Exploración con bajo coste de fracaso | Maximax | Ignora el peor caso; no lo uses si el fracaso es caro |
| Seguridad, supervivencia, pérdidas inasumibles | Maximin (beneficios) / minimax (pérdidas) | Puede rechazar opciones excelentes por un escenario improbable |
| Incertidumbre estratégica; se teme el "debí haber elegido otra" | Arrepentimiento minimax (Savage) | Puede cambiar si se añade una alternativa irrelevante |
| Grado de optimismo conocido | Hurwicz con α declarado | α inventado = falsa precisión; muestra el barrido de α |
| Ignorancia total y simetría real entre estados | Laplace | La equiprobabilidad es un supuesto; justifícalo |
| Probabilidades fundamentadas | Utilidad esperada | La aversión al riesgo va en la utilidad, no en las probabilidades |
| Objetivos contrapuestos | Pareto + trade-offs | Pesos arbitrarios |
| Otros actores con intereses propios | Teoría de juegos | Suponer suma cero cuando no lo es |
| Decisión ordinaria y reversible | Satisficing | Umbral de aspiración no declarado |
| Información insuficiente | Valor de la información | Retrasar sin límite (parálisis) |
| Recomendación sensible a supuestos | Análisis de sensibilidad | Presentar un único número |
| Costosa e irreversible | Robustez, escenarios, preservación de opciones | Sobreanálisis de lo secundario |

## Cuando los criterios discrepan

Es información, no un fallo. Explica qué supuesto decide (actitud ante el riesgo, probabilidad de un estado, valor de α) y, si ese supuesto es una preferencia del usuario, pregúntale en lugar de elegir por él.

## Fuentes

Clasificación riesgo/incertidumbre: Knight (1921); SEP "Risk" (Hansson). Selección de criterios bajo ignorancia: SEP "Rivals to Expected Utility" (Buchak).
