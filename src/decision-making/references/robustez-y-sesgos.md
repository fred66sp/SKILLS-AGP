# Robustez, sensibilidad y sesgos

## Robustez

- **Escenarios:** evalúa cada alternativa en al menos un escenario favorable, uno esperado y uno adverso plausible. Una alternativa robusta es aceptable en todos, aunque no sea la mejor en ninguno.
- **Sensibilidad:** identifica el supuesto del que más depende la recomendación y pregunta: ¿cuánto tendría que cambiar para que ganara otra alternativa? Si el cambio necesario es razonable, la decisión es frágil: dilo.
  - Con matriz: varía la probabilidad o el valor crítico; el barrido de Hurwicz de `criterios.py` muestra el punto de corte de la actitud ante el riesgo.
  - Con pesos: prueba si la elección cambia al mover cada peso ±25 % (un margen orientativo, no una regla).
- **Contraejemplos:** busca activamente un caso en que la alternativa recomendada salga mal. Si lo encuentras, valora su probabilidad y su gravedad.
- **Premortem (D3):** imagina que, dentro de un tiempo, la decisión ha fracasado; enumera las causas más plausibles y comprueba si alguna se puede mitigar ahora (Klein, *Harvard Business Review*, 2007).
- **Contraste independiente (D3):** si hay subagentes u otros revisores, pide su análisis sin mostrarles tu conclusión. La autocrítica del mismo modelo sobre su propia respuesta no es independiente.

## Sesgos que revisar

| Sesgo | Señal | Contramedida |
|---|---|---|
| Confirmación | Solo se buscan datos a favor de la opción preferida | Busca el mejor argumento en contra |
| Anclaje | La primera cifra o propuesta condiciona el resto | Estima antes de mirar la propuesta ajena; usa rangos |
| Exceso de confianza | Rangos estrechos, "seguro que" sin base | Ensancha rangos; pregunta qué podría fallar |
| Aversión a las pérdidas | Se rechaza un cambio solo porque implica perder algo | Compara resultados finales, no ganancias y pérdidas respecto al punto de partida |
| Costes hundidos | "Ya hemos invertido mucho" | Evalúa solo costes y beneficios futuros |
| Disponibilidad | Lo reciente o llamativo parece más probable | Busca frecuencias o tasas base |
| Falso consenso | Se supone que el usuario u otros piensan igual | Pregunta o declara el supuesto |
| Retrospectivo | Se juzga la decisión solo por su resultado | Juzga por la información disponible al decidir |
| Encuadre | La elección cambia según se presente como ganancia o pérdida | Reformula en el encuadre contrario y comprueba si cambia |

Kahneman y Tversky documentaron el encuadre, la aversión a las pérdidas (teoría de las perspectivas) y las heurísticas de anclaje y disponibilidad.

## Fuentes

Tversky y Kahneman (1974, 1981); Kahneman y Tversky (1979); Klein (2007).
