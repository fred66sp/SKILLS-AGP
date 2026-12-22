# Decisiones secuenciales y racionalidad limitada

## Decisiones secuenciales

Una decisión es secuencial cuando altera las alternativas, la información o los costes de decisiones posteriores.

- **Preservar opciones.** Ante incertidumbre alta, valora más la alternativa que deja más caminos abiertos o que permite rectificar barato.
- **Reversibilidad.** Distingue decisiones reversibles (se pueden deshacer a un coste bajo) de irreversibles. Las reversibles se toman rápido y se corrigen; las irreversibles merecen análisis.
- **Prueba reversible.** Si una prueba acotada (piloto, rama, despliegue parcial, periodo de prueba) aporta la información que falta a un coste menor que el error, suele ser la mejor alternativa.
- **Posponer** es una alternativa legítima si la información llegará y esperar cuesta poco. Tiene coste: decláralo.
- **Árboles de decisión** para modelarlo cuando hay números: ver `riesgo-y-utilidad.md`.

## Racionalidad limitada (Simon)

El análisis tiene coste: tiempo, contexto, tokens, atención del usuario. Simon propuso que los decisores reales no maximizan, sino que buscan alternativas hasta encontrar una que alcanza un **nivel de aspiración** (satisficing).

- **Satisficing:** fija el umbral de "suficientemente bueno" antes de buscar; toma la primera alternativa que lo cumple. Adecuado para decisiones ordinarias y reversibles.
- **Coste de oportunidad:** el tiempo dedicado a decidir es tiempo que no se dedica a otra cosa; incluye el coste de no actuar.
- **Heurísticas:** útiles si el entorno es regular y el error es barato; peligrosas en entornos nuevos o con errores caros.

## Condiciones de parada

Para de analizar en cuanto se cumpla una:

1. Hay una alternativa que cumple todas las restricciones y está suficientemente fundamentada para la profundidad elegida.
2. La recomendación no cambia ante variaciones razonables de los supuestos relevantes.
3. Obtener más información no compensa su coste o su retraso.
4. Se alcanza el esfuerzo razonable para el nivel (D1: unas líneas; D2: un contraste de escenarios; D3: robustez y sensibilidad completas).
5. La decisión corresponde al usuario.

Si paras por el punto 4 sin resolver una incertidumbre relevante, decláralo como limitación y propone cómo resolverla.

## Fuentes

Simon (1955); SEP "Bounded Rationality" (Wheeler).
