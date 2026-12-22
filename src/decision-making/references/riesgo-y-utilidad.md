# Decisiones bajo riesgo

Bajo riesgo hay probabilidades fundamentadas: frecuencias observadas, datos o una base declarada. Si las probabilidades son conjeturas sin base, el problema es de incertidumbre (`criterios-incertidumbre.md`) o se trabaja con rangos.

## Valor esperado (VE)

- **Procedimiento:** VE(a) = Σ p(estado) · resultado(a, estado). Elige el mayor (el menor con costes).
- **Úsalo:** decisiones repetidas en las que los resultados son pequeños respecto a la capacidad de absorber pérdidas.
- **No lo uses:** si un resultado es ruinoso o irreversible; el promedio oculta la ruina.

## Utilidad esperada (UE)

- **Fundamento:** von Neumann y Morgenstern (1944) demuestran que unas preferencias sobre loterías que cumplen completitud, transitividad, continuidad e independencia se representan maximizando la utilidad esperada, con una utilidad única salvo transformación lineal positiva. Savage (1954) obtiene a la vez probabilidad subjetiva y utilidad a partir de preferencias entre actos (funciones de estados a resultados).
- **Práctica:** la aversión al riesgo se recoge en la forma de la utilidad (cóncava), no manipulando las probabilidades.
- **Limitaciones:** las paradojas de Allais y Ellsberg muestran preferencias aparentemente razonables que violan la independencia; existen rivales normativos (utilidad esperada ponderada por riesgo de Buchak, probabilidades imprecisas). Si el usuario muestra ese tipo de preferencias, no las llames irracionales: aclara el criterio.
- **Regla operativa:** casi nunca hay una función de utilidad conocida. No la inventes: razona de forma cualitativa ("el peor caso es inasumible, así que pesa más") o pregunta por la tolerancia al riesgo.

## Árboles de decisión (decisiones secuenciales)

- Nodos de decisión (cuadrados), nodos de azar (círculos), hojas con resultado.
- Se construyen de la raíz a las hojas y se evalúan **de las hojas a la raíz**: en un nodo de azar, el valor esperado (o el criterio elegido); en un nodo de decisión, la mejor rama. Las ramas descartadas se podan.
- Útiles para ver cuándo conviene obtener información antes de comprometerse.

## Actualización bayesiana

- Solo con una probabilidad previa defendible y una verosimilitud conocida del indicio: P(H|E) = P(E|H) · P(H) / P(E).
- **Trampa frecuente:** olvidar la tasa base (falsos positivos de una prueba sobre un suceso raro).
- Si no hay números defendibles, aplica la lógica de forma cualitativa: ¿este indicio es mucho más probable si H es cierta que si no lo es?

## Valor de la información

- **EVPI** (valor esperado de la información perfecta) = valor esperado eligiendo lo mejor en cada estado − valor esperado de la mejor alternativa sin información. Es el máximo que tiene sentido pagar por conocer el estado. `criterios.py` lo calcula si se dan probabilidades.
- La información imperfecta vale menos que el EVPI.
- **Regla operativa sin números:** obtener información compensa si (1) podría cambiar la decisión, (2) cuesta menos que el error que evita y (3) el retraso es asumible. Si no podría cambiar la decisión, no la busques.

## Fuentes

von Neumann y Morgenstern (1944); Savage (1954); SEP "Decision Theory"; SEP "Expected Utility" (Briggs); SEP "Rivals to Expected Utility" (Buchak); Ramos et al. (Comillas) para árboles y EVPI.
