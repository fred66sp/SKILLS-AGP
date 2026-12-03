# Terminología de la modalidad en español técnico

Tabla de decisión para las formas que expresan obligación, prohibición, permiso, recomendación, capacidad y probabilidad. No es un diccionario: fija qué forma usar cuando la modalidad tiene consecuencias operativas y qué alternativas se evitan por ambiguas.

## Cómo se usa

1. Localiza la forma modal del original y decide qué sentido tiene en su contexto, no qué sentido suele tener.
2. Si el contexto no basta para decidir entre dos sentidos, no elijas: aplica la sección «Casos que exigen decisión del autor».
3. Sustituye solo la forma modal; conserva el resto de la oración, el actor y las condiciones.
4. Declara la regla aplicada con el identificador de `references/reglas.md` (`L02`, `L03`, `O02`, `I02`).

## Tabla de modalidad

| Concepto | Forma recomendada | Formas ambiguas que se evitan | Por qué | Fuente | Ámbito |
|---|---|---|---|---|---|
| Obligación | `debe` + infinitivo; `está obligado a`; `es obligatorio` | `tiene que` (coloquial), `ha de` (literario), `debería` | `debería` recomienda o atenúa; `ha de` suena arcaico y se confunde con futuro | [RAE/DPD] «deber» | ambos |
| Prohibición | `tiene prohibido` + infinitivo; `está prohibido`; `queda prohibido` | `no debe`, `no puede` | `no debe` admite lectura de ausencia de obligación; `no puede` admite incapacidad | [RAE/DPD]; [diseño propio] | ambos |
| Permiso o facultad | `tiene permiso para`; `está autorizado a`; `puede`, si el contexto ya fijó el sentido | `podrá` (futuro, permiso o capacidad), `le es lícito` | `podrá` mezcla futuro y habilitación; el lector no sabe si hoy ya puede | [RAE/DPD]; [diseño propio] | estricto |
| Ausencia de obligación | `no está obligado a`; `no es obligatorio`; `es opcional` | `no debe` | `no debe` se lee como prohibición con más frecuencia que como permiso de omisión | [diseño propio] | ambos |
| Recomendación | `se recomienda`; `conviene`; `es aconsejable` | `debería`, `sería bueno`, `es deseable` | `debería` no distingue recomendación de expectativa; `sería bueno` es juicio sin responsable | [RAE/DPD]; [Guía panhispánica 2024] | ambos |
| Capacidad | `tiene capacidad para`; `es capaz de`; `puede`, si el contexto ya fijó el sentido | `puede` aislado, `es posible` | La capacidad del sistema no es un permiso ni una posibilidad del mundo | [RAE/DPD] «poder» | estricto |
| Posibilidad | `es posible que` + subjuntivo; `puede ocurrir que` | `puede` aislado, `podría` sin complemento | `podría` expresa posibilidad y también cortesía o hipótesis; el contexto debe fijarlo | [RAE/DPD] | ambos |
| Probabilidad o inferencia | `es probable que` + subjuntivo; `probablemente` | `debe de` + infinitivo, `debe` + infinitivo con sentido de conjetura | `debe de` es correcto para la conjetura, pero en técnico se confunde con `debe` de obligación; se reformula | [RAE/DPD] «deber» | ambos |
| Necesidad lógica | `es condición necesaria para`; `requiere`; `solo si` | `es necesario` aislado, `hace falta` | `es necesario` se confunde con obligación deontológica | [diseño propio] | estricto |
| Suficiencia | `es condición suficiente para`; `basta con` | `con que` aislado, `es suficiente` sin complemento | Sin complemento no se sabe suficiente para qué ni para quién | [diseño propio] | estricto |

## Reglas de reemplazo

| Expresión original | Sentido que puede tener | Reemplazo | Nota | Fuente | Ámbito |
|---|---|---|---|---|---|
| `no debe X` | Prohibición | `tiene prohibido X` | Es la lectura más frecuente; si el autor quería la otra, se corrige con la siguiente fila | [diseño propio] | ambos |
| `no debe X` | Ausencia de obligación | `no está obligado a X`; `X es opcional` | Nunca se elige por preferencia: se pregunta si el original no lo aclara | [diseño propio] | ambos |
| `puede X` | Permiso | `tiene permiso para X`; `está autorizado a X` | Conserva el actor y el alcance del permiso | [RAE/DPD] «poder» | ambos |
| `puede X` | Capacidad | `tiene capacidad para X`; `es capaz de X` | Propio de sistemas y componentes, no de personas con autorización | [RAE/DPD] «poder» | ambos |
| `puede X` | Posibilidad | `es posible que X` + subjuntivo | Cambia el modo verbal; revisa la concordancia | [RAE/DPD] «poder» | ambos |
| `podrá X` | Permiso futuro | `tendrá permiso para X a partir de <fecha>` | No se inventa la fecha; si falta, se marca | [diseño propio] | estricto |
| `podrá X` | Capacidad futura | `tendrá capacidad para X` | Distingue la capacidad técnica de la habilitación | [diseño propio] | estricto |
| `debe de X` | Conjetura | `es probable que X` | En técnico se evita `debe de` por su confusión con `debe` | [RAE/DPD] «deber» | ambos |
| `debería X` | Recomendación | `se recomienda X` | `debería` también expresa expectativa; se explicita | [RAE/DPD] | ambos |
| `debería X` | Expectativa | `se espera que X` | No es una obligación ni una recomendación | [diseño propio] | ambos |
| `es necesario X` | Obligación | `es obligatorio X`; `debe X` | `necesario` describe una condición, no una conducta | [diseño propio] | ambos |
| `es necesario X` | Condición necesaria | `X es condición necesaria para Y` | Cambia la estructura; conserva Y y su alcance | [diseño propio] | ambos |
| `hay que X` | Obligación sin actor | `<Actor> debe X` | El original oculta quién ejecuta; si no se sabe, se marca | [RAE/DPD] «haber»; [diseño propio] | estricto |
| `se debe X` | Obligación sin actor | `<Actor> debe X` | La pasiva refleja oculta el responsable | [RAE/DPD] «se» | estricto |
| `no está permitido X` | Prohibición | `está prohibido X` | Equivalente, pero la positiva es más directa | [diseño propio] | ambos |
| `no es posible X` | Prohibición o incapacidad | `está prohibido X` / `no tiene capacidad para X` | Dos lecturas incompatibles; se pregunta si el contexto no decide | [diseño propio] | ambos |
| `conviene X` | Recomendación débil | `se recomienda X` | `conviene` puede leerse como conveniencia, no como consejo | [Guía panhispánica 2024] | ambos |
| `es deseable X` | Recomendación | `se recomienda X` | Sin responsable ni criterio de cumplimiento | [Guía panhispánica 2024] | ambos |
| `en la medida de lo posible` | Condición implícita | `<Condición explícita>` | No define el límite; se marca la condición que falta | [Guía panhispánica 2024] | ambos |
| `si procede` | Condición implícita | `si <condición>` | `procede` remite a un criterio no escrito | [Guía panhispánica 2024] | ambos |

## Casos que exigen decisión del autor

No se resuelven con la tabla porque la tabla no conoce el sistema:

- `no debe X` sin contexto que fije si prohíbe o si no obliga.
- `podrá X` sin fecha ni condición de habilitación.
- `es necesario X` sin decir si es obligación o condición necesaria.
- `puede X` donde las tres lecturas —permiso, capacidad, posibilidad— siguen abiertas tras leer el párrafo.
- `adecuado`, `suficiente`, `antiguo`, `reciente` sin criterio, umbral o plazo.
- `el responsable`, `el sistema`, `el servicio` cuando el documento no ha fijado a qué rol o componente se refieren.

En estos casos se entrega el texto con el hueco marcado y la pregunta mínima del anexo de `SKILL.md`. No se elige la lectura «más probable» ni se añade un plazo verosímil.

## Cuando el dominio introduce términos propios

1. **Glosario primero.** Todo dominio con términos propios —estados de un pedido, códigos de error, roles, entidades— mantiene su glosario en el proyecto, no en esta skill. El glosario fija el término, su definición y sus sinónimos admitidos.
2. **Un término, un concepto.** Si el glosario admite dos formas, el texto elige una y la mantiene. La variación se declara.
3. **No se renombra lo establecido.** Un término fijado por el código, el contrato o la norma se conserva aunque exista un sinónimo más corriente. Se glosa en prosa si hace falta.
4. **Extranjerismos y siglas.** Se conserva la forma fijada por el proyecto; en su primera aparición se desarrolla la sigla o se glosa el extranjerismo. No se traduce un nombre de campo, una ruta ni un comando.
5. **Neologismos.** Si el dominio no tiene término y el texto lo inventa, se propone uno y se declara la propuesta como tal; no se presenta como terminología establecida.
6. **Conflicto con la RAE.** Si la forma del dominio se aparta de la recomendación académica —por ejemplo, un nombre propio o una marca—, gana el dominio y se declara la excepción.
