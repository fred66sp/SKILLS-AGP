# Ejemplos

Cada ejemplo muestra **qué criterio se elige y por qué**, no solo el cálculo.

## 1. Trivial: no se analiza (D0) — software

*"¿Nombro la variable `total` o `sum`?"* → Decide directamente según la convención del código. Una matriz de decisión aquí es un error de proporcionalidad.

## 2. Los criterios discrepan — gestión empresarial

Lanzar un producto en 1, 2, 3 o 4 lotes con demanda incierta (matriz de Comillas en `criterios-incertidumbre.md`). Maximin → A1; maximax → A4; Savage y valor esperado → A3. **Recomendación:** A3, salvo que el usuario no pueda asumir pérdidas en ningún escenario (entonces A1). La discrepancia se debe a la actitud ante el riesgo, que es del usuario: si no la ha declarado, se le pregunta.

## 3. Una restricción invalida la mejor opción — seguridad

Tres proveedores de autenticación. El B es el más barato y el más rápido de integrar, pero almacena datos fuera de la jurisdicción exigida. → B queda **fuera** (restricción no compensable); la comparación se hace entre A y C. No se escribe "B gana en 4 de 5 criterios".

## 4. Lo mejor es no actuar — operaciones

Una alerta de latencia aparece a las 03:00; el sistema se recupera solo y los indicadores son normales. Reiniciar el clúster tiene un riesgo propio. → Alternativas: reiniciar, escalar, **no actuar y vigilar**. Con la evidencia disponible, no actuar domina: el coste de esperar es bajo y la acción tiene riesgo. Se declara qué señal cambiaría la decisión.

## 5. Prueba reversible — arquitectura

¿Migrar toda la persistencia a una base de datos nueva? Rendimiento real desconocido; la migración completa es cara de revertir. → Probar con un servicio no crítico durante dos semanas con criterio de éxito definido de antemano. La información que da la prueba vale más que su coste (valor de la información, decisión secuencial).

## 6. Sin datos cuantitativos — investigación

Elegir entre dos líneas de investigación sin estimaciones fiables de éxito. → No se inventan probabilidades. Comparación cualitativa: qué aprende cada línea aunque fracase, cuál preserva más opciones, cuál tiene el peor caso más asumible. Si la diferencia no es clara, se propone el hito barato que la aclararía.

## 7. Se eleva al usuario — asignación de recursos

Repartir el presupuesto del trimestre entre dos equipos. El análisis muestra que la elección depende de si el objetivo es crecer o reducir riesgo, y esa prioridad no está definida. → El agente presenta el trade-off y pregunta: "¿Priorizamos crecimiento o estabilidad este trimestre?". No elige por el usuario ni ejecuta el reparto.

## 8. Un supuesto cambia la recomendación — decisión personal

¿Comprar o alquilar vivienda? La compra gana si la permanencia supera unos 7 años (con supuestos declarados de precio, tipo y costes); por debajo, gana el alquiler. → La recomendación se condiciona al supuesto crítico: "si piensas quedarte más de ~7 años, comprar; si no lo sabes, alquilar preserva opciones". Ningún dato se presenta como hecho sin serlo. No es asesoramiento financiero personalizado: se muestra el razonamiento, no una orden de compra.

## 9. Interacción estratégica — negociación

Dos empresas fijan precios. Bajar el precio domina para ambas, pero si ambas lo bajan, las dos ganan menos (estructura de dilema del prisionero). → Si la interacción se repite, mantener el precio y responder a una bajada puede sostener la cooperación. No es de suma cero: ambas prefieren el resultado cooperativo.

## 10. Adversario — seguridad

Elegir qué control desplegar con presupuesto para uno solo. El atacante elegirá la vía menos protegida. → Criterio minimax de pérdidas: el control que minimiza la pérdida máxima frente al mejor ataque, no el que reduce la pérdida esperada contra un atacante aleatorio.
