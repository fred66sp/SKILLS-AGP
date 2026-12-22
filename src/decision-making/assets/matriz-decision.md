# Matriz de decisión

**Restricciones obligatorias (filtro, no se compensan):** [...]

| Criterio (unidad, más/menos es mejor) | Peso (solo si lo da el usuario) | Alt. A | Alt. B | Alt. C |
|---|---|---|---|---|
| [coste, €, menos] | [—] | [valor · H/E] | | |
| [riesgo, cualitativo] | [—] | | | |
| **¿Cumple restricciones?** | | sí/no | sí/no | sí/no |
| **¿Dominada?** | | no / por X | | |

H = hecho, E = estimación (indica la base).

**Trade-offs entre no dominadas:** [qué se gana y qué se pierde con cada una]

## Matriz de resultados (entrada de `scripts/criterios.py`)

```json
{
  "tipo": "beneficio",
  "alternativas": ["A", "B"],
  "estados": ["E1", "E2"],
  "valores": [["100", "-20"], ["40", "30"]],
  "probabilidades": null,
  "alfa": null
}
```
