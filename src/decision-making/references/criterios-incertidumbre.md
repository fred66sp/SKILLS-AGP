# Criterios bajo incertidumbre (sin probabilidades fiables)

Matriz de resultados: filas = alternativas, columnas = estados de la naturaleza. Declara siempre si los valores son **beneficios** (más es mejor) o **pérdidas/costes** (menos es mejor): los criterios se invierten.

`scripts/criterios.py` calcula todos los criterios de esta página con aritmética exacta, informa de empates y alternativas dominadas, y hace el barrido de Hurwicz.

## Paso previo: dominancia

A domina a B si A es igual o mejor en todos los estados y estrictamente mejor en alguno. Elimina B antes de aplicar ningún criterio.

## Maximax (optimista)

- **Procedimiento:** para cada alternativa, toma su mejor resultado; elige la de mayor mejor resultado. Con pérdidas, el equivalente es **minimin** (menor pérdida mínima).
- **Supuestos:** el mejor estado es alcanzable y el fracaso es asumible.
- **Úsalo:** exploración barata, apuestas pequeñas y reversibles.
- **No lo uses:** si el peor caso es grave o irreversible.

## Maximin (Wald, pesimista)

- **Procedimiento (beneficios):** para cada alternativa, su peor resultado; elige el mayor de esos mínimos.
- **Minimax de pérdidas:** para cada alternativa, su mayor pérdida; elige la menor de esas pérdidas máximas. Es el mismo criterio pesimista aplicado a costes. **No confundir con el arrepentimiento minimax de Savage.**
- **Úsalo:** seguridad, supervivencia, pérdidas inasumibles, adversario que elige el peor estado.
- **Limitación:** ignora todo salvo el peor caso; puede rechazar una opción muy buena por un escenario remoto.
- **Origen:** Wald, *Statistical Decision Functions* (1950).

## Arrepentimiento minimax (Savage)

- **Procedimiento:**
  1. Por cada estado, toma el mejor resultado de la columna.
  2. Arrepentimiento de cada celda = mejor de la columna − valor de la celda (con pérdidas: valor de la celda − menor pérdida de la columna).
  3. Para cada alternativa, su arrepentimiento máximo; elige el menor.
- **Mide:** el coste de oportunidad de no haber acertado el estado.
- **Úsalo:** cuando importa no quedar muy lejos de la mejor decisión posible a posteriori.
- **Limitación:** añadir una alternativa que no se elegiría puede cambiar la elección (viola la independencia de alternativas irrelevantes).
- **Origen:** Savage, "The Theory of Statistical Decision", *JASA* (1951).

## Hurwicz (coeficiente de optimismo α)

- **Procedimiento:** H = α · mejor + (1 − α) · peor, con α ∈ [0, 1]. α = 0 es maximin; α = 1 es maximax.
- **Supuesto crítico:** α expresa la actitud del decisor. Si nadie la ha declarado, **no inventes α**: muestra el barrido de α (`criterios.py` da los puntos de corte) y pregunta o informa del intervalo en que gana cada alternativa.
- **Limitación:** ignora los resultados intermedios.
- **Origen:** Hurwicz (1951), documento de trabajo de la Cowles Commission; formulación recogida en SEP "Rivals to Expected Utility".

## Laplace (razón insuficiente)

- **Procedimiento:** media aritmética de cada fila (todos los estados con la misma probabilidad); elige la mayor (o la menor, con pérdidas).
- **Supuesto:** no hay ninguna razón para considerar un estado más probable que otro. Es un supuesto fuerte: justifícalo o no lo uses.
- **Limitación:** el resultado depende de cómo se dividan los estados (partir un estado en dos cambia su peso).
- **Atención:** algunos textos (p. ej. Ramos et al., Comillas) llaman "criterio de Laplace" al valor esperado con probabilidades conocidas. Aquí, Laplace significa solo equiprobabilidad bajo ignorancia; con probabilidades conocidas, usa valor o utilidad esperada (`riesgo-y-utilidad.md`).

## Ejemplo resuelto con resultado conocido

Fuente: Ramos, Sánchez y Wogrin, *Decision Theory*, ETSI ICAI (Comillas), pp. 9-10. Beneficios.

| | D1 | D2 | D3 | D4 |
|---|---|---|---|---|
| A1 | 1500 | 1500 | 1500 | 1500 |
| A2 | 500 | 3000 | 3000 | 3000 |
| A3 | −500 | 2000 | 4500 | 4500 |
| A4 | −1500 | 1000 | 3500 | 6000 |

- Maximax → A4 (6000). Maximin → A1 (1500).
- Savage: arrepentimientos máximos 4500, 3000, 2000, 3000 → A3.
- Hurwicz: A1 si α < 0,4; A4 si α > 0,4; con α = 0,4 empatan las cuatro (1500).
- Laplace: 1500, 2375, 2625, 2250 → A3.
- Con probabilidades (0,1; 0,3; 0,4; 0,2): valor esperado 1500, 2750, 3250, 2750 → A3; EVPI = 4050 − 3250 = 800.

Lectura: los criterios discrepan. A3 es la elección robusta por arrepentimiento y por valor esperado; A1 solo si lo prioritario es no perder nunca; A4 solo con mucho optimismo. La discrepancia se explica por la actitud ante el riesgo, que es una preferencia del decisor.
