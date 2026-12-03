# Catálogo de reglas del español técnico controlado

Catálogo de criterios, no analizador. Cada regla tiene un identificador estable para que la revisión se pueda nombrar y contrastar. La numeración es secuencial por dominio; no se reutiliza un identificador retirado.

| Prefijo | Dominio | Qué cubre |
|---|---|---|
| `L` | Léxico | Precisión y estabilidad de las palabras |
| `S` | Sintáctico | Estructura de la oración y alcance de sus elementos |
| `O` | Lógico-operativo | Condiciones, modalidad, cuantificadores, contradicciones |
| `I` | Informativo | Lo que el texto da por sabido o afirma sin decirlo |
| `D` | Documental | Organización, enumeraciones y referencias |

## Cómo se usa

1. Recorre el texto y anota los identificadores aplicables con el fragmento; no corrijas en esta pasada.
2. Distingue reglas verificables —orden, elisión, modalidad explícita— de reglas que exigen juicio —vaguedad, registro, presuposición—. Las segundas se aplican como dirección, no como sustitución mecánica.
3. Aplica primero las que no cambian el significado y después las que dependen del contexto.
4. Si una corrección mejora la forma pero altera el significado, no se aplica: prevalece la fidelidad semántica.

Un caso conocido sin regla propia: la ambigüedad condicional-iterativa de `cuando` («elimina el registro cuando el usuario lo pida»: una vez, o siempre que ocurra). En estricto, si el contexto no la decide, es ambigüedad de la clase del anexo; la regla S03 cubre el orden, pero no este alcance, y no se inventa lectura.

Los ejemplos de corrección muestran la forma; los datos concretos —actor, plazo, campo o umbral— los aporta el documento, no el ejemplo. Un ejemplo que rellena un hueco con datos inventados sirve para ilustrar la construcción, no para copiarse como reescritura.

Fuentes: `[RAE/DPD]` remite al *Diccionario panhispánico de dudas* y a la *Nueva gramática*; `[Guía panhispánica 2024]`, a la *Guía panhispánica de lenguaje claro y accesible* (RAE-ASALE, 2024); `[BOE técnica normativa]`, a las Directrices de técnica normativa (BOE-A-2005-13020); `[ASD-STE100-I9]`, a los principios públicos de ASD-STE100 Issue 9 citados como categorías; `[diseño propio]`, a convenciones de este paquete para el trabajo entre agentes, que no son norma oficial.

---

## L. Precisión léxica

### L01. Un término por concepto
**Descripción:** Asigna un único término a cada concepto y úsalo de forma estable. No alternes sinónimos elegantes para evitar la repetición.
**Justificación:** La variación léxica obliga al lector a decidir si dos palabras designan lo mismo; en un contrato o una instrucción, esa duda se convierte en una interpretación distinta.
**Ámbito:** estricto y flexible.
**Incorrecto:** «El analista genera el informe, revisa el documento y publica el texto.»
**Corregido:** «El analista genera el informe, lo revisa y lo publica.»
**Excepciones:** La variación es admisible en prosa expositiva cuando el término repetido resultaría ambiguo por polisemia; en ese caso se declara el sinónimo.
**Fuente:** [ASD-STE100-I9] como categoría; [Guía panhispánica 2024] para el efecto de la variación en la claridad.

### L02. Modalidad explícita
**Descripción:** `puede` cubre permiso, capacidad y posibilidad. En modo estricto, sustituye la forma ambigua por la que corresponda: `tiene permiso para`, `tiene capacidad para`, `es posible que`.
**Justificación:** Tres lecturas operativas distintas comparten una sola forma; el lector elige la que le conviene.
**Ámbito:** estricto obligatorio; flexible cuando el contexto no desambigua.
**Ambiguo:** «El agente puede acceder al registro.»
**Corregido:** «El agente tiene permiso para acceder al registro» / «El agente tiene capacidad para acceder al registro» / «Es posible que el agente acceda al registro.»
**Excepciones:** En flexible, `puede` se conserva si el párrafo ya ha fijado el sentido.
**Fuente:** [RAE/DPD] sobre la polisemia de `poder`; [diseño propio] para la explicitación obligatoria en estricto.

### L03. `deber` frente a `deber de`
**Descripción:** `debe` + infinitivo expresa obligación; `debe de` + infinitivo expresa conjetura. No los intercambies.
**Justificación:** La confusión convierte una obligación en una sospecha o una sospecha en una orden.
**Ámbito:** ambos.
**Incorrecto:** «El servicio debe de reiniciarse tras el fallo» (si la intención es obligatoria).
**Corregido:** «El servicio debe reiniciarse tras el fallo» (obligación) / «Es probable que el servicio se haya reiniciado tras el fallo» (conjetura).
**Excepciones:** No hay excepción a la distinción; la conjetura se reformula para no depender de una forma que muchos lectores confunden.
**Fuente:** [RAE/DPD], entrada «deber».

### L04. Verbos concretos frente a comodines
**Descripción:** Sustituye `gestionar`, `procesar`, `realizar`, `llevar a cabo`, `optimizar` y `validar` cuando no digan qué acción concreta se ejecuta.
**Justificación:** Un verbo comodín oculta la operación y permite que cada implementación haga algo distinto.
**Ámbito:** estricto obligatorio; flexible cuando el verbo ya está definido en el dominio.
**Ambiguo:** «El sistema procesa la solicitud y la gestiona.»
**Corregido:** «El sistema comprueba el formato de la solicitud, la registra y la envía al servicio de pagos.»
**Excepciones:** Un término del dominio con definición propia —`procesar` en un motor de flujos— se conserva y se remite a su definición.
**Fuente:** [Guía panhispánica 2024] sobre vaguedad; [diseño propio] para el criterio operativo.

### L05. Vaguedad sin referente
**Descripción:** `varios`, `algunos`, `adecuado`, `rápido`, `suficiente`, `reciente`, `antiguo`, `normal` y `óptimo` no significan nada sin una referencia. Exige cantidad, criterio, umbral o plazo; si no existe, señálalo.
**Justificación:** Un umbral implícito se rellena con el criterio de cada lector, y las lecturas divergen justo donde el texto debía decidir.
**Ámbito:** estricto obligatorio; flexible se reduce la vaguedad cuando oscurece el contenido.
**Ambiguo:** «El sistema responde rápido a las peticiones recientes.»
**Corregido:** No se corrige inventando: se marca «el sistema responde en \<umbral de latencia\> a las peticiones de los últimos \<ventana temporal\>» y se pregunta por ambos.
**Excepciones:** La vaguedad deliberada es legítima en un resumen ejecutivo; se declara como tal.
**Fuente:** [Guía panhispánica 2024], categoría de vaguedad; [BOE técnica normativa] para la exigencia de precisión.

### L06. Términos propios del dominio
**Descripción:** Cuando el dominio introduce términos propios —estados, códigos, roles, entidades—, no los sustituyas por sinónimos corrientes. Defínelos en el glosario del proyecto en su primera aparición relevante o remite a él.
**Justificación:** Renombrar un término técnico rompe la correspondencia con el código, el contrato o la norma, aunque la frase suene más clara.
**Ámbito:** ambos.
**Incorrecto:** «El *worker* reclama el trabajo pendiente» → «El trabajador coge el trabajo que falta».
**Corregido:** «El *worker* reclama el trabajo pendiente» (con `worker` definido en el glosario).
**Excepciones:** Si el término es un extranjerismo innecesario y el proyecto no lo ha fijado, se propone el equivalente y se declara el cambio.
**Fuente:** [ASD-STE100-I9] para el glosario de dominio; [Guía panhispánica 2024] para no empobrecer el léxico especializado.

---

## S. Estructura sintáctica

### S01. Una acción principal por oración
**Descripción:** Cada oración en modo estricto contiene una instrucción o una afirmación principal. Las acciones sucesivas se separan en oraciones o en una lista ordenada.
**Justificación:** Varias acciones coordinadas en una frase esconden el orden, la dependencia y el alcance de las condiciones.
**Ámbito:** estricto obligatorio; flexible como dirección.
**Incorrecto:** «El agente valida la entrada, comprueba los permisos y registra el resultado.»
**Corregido:** «El agente valida la entrada. Después comprueba los permisos. Por último, registra el resultado.»
**Excepciones:** Las acciones simultáneas o inseparables pueden compartir oración si se declara que lo son.
**Fuente:** [ASD-STE100-I9] como categoría; [Guía panhispánica 2024] para el efecto de la oración sobrecargada.

### S02. Agente, sujeto y complementos explícitos
**Descripción:** No elidas el sujeto, el verbo ni el artículo cuando su ausencia obliga a inferir quién actúa o qué se ve afectado. Nombra el agente de cada acción.
**Justificación:** La elisión es natural en español, pero en un procedimiento convierte una instrucción en un acertijo sobre quién la ejecuta.
**Ámbito:** estricto obligatorio; flexible como dirección contra el telegráfico.
**Ambiguo:** «Se validará y, si procede, se eliminará.»
**Corregido:** «El servicio de validación comprueba el fichero. Si la comprobación falla, el servicio elimina el fichero temporal.»
**Excepciones:** El agente genérico es admisible cuando el propio documento lo ha fijado y no hay más de un candidato.
**Fuente:** [ASD-STE100-I9] para no elidir sujeto, verbo y artículo; [RAE/DPD] sobre el `se` impersonal y la pasiva refleja.

### S03. Condición antes de la acción
**Descripción:** Enuncia la condición antes de la acción que depende de ella, y no la confundas con una acción independiente.
**Justificación:** Si la condición aparece después, el lector puede ejecutar la acción y descubrir tarde que no procedía.
**Ámbito:** estricto obligatorio; flexible como dirección.
**Incorrecto:** «Elimina el fichero temporal si la validación ha fallado.»
**Corregido:** «Si la validación ha fallado, elimina el fichero temporal.»
**Excepciones:** La condición puede ir después si el orden textual lo exige —una lista de excepciones— y se marca con puntuación inequívoca.
**Fuente:** [ASD-STE100-I9] como categoría; [BOE técnica normativa] para el orden normal antes del excepcional.

### S04. Orden significativo de ejecución
**Descripción:** Conserva el orden de los pasos y no fundas secuencias en coordinaciones que permitan ejecutarlas en paralelo. Si el orden importa, dilo.
**Justificación:** Una reescritura que reordena pasos cambia el procedimiento aunque las palabras sean sinónimas.
**Ámbito:** estricto obligatorio.
**Incorrecto:** «Firma el documento y obtén el certificado» (el original decía: primero el certificado, después la firma).
**Corregido:** «Obtén el certificado. Después firma el documento.»
**Excepciones:** Si el orden es indiferente, se declara «en cualquier orden» para que el lector no suponga una secuencia.
**Fuente:** [diseño propio] para el trabajo entre agentes; [BOE técnica normativa] para el orden de los enunciados.

### S05. Alcance de la negación
**Descripción:** Coloca la negación de forma que afecte exactamente a lo que se quiere negar. `Todos no pueden` es ambiguo entre `ninguno puede` y `no todos pueden`; `no debe X o Y` no aclara si niega ambos; dos negaciones no se cancelan por lógica.
**Justificación:** El alcance de `no`, `nunca`, `ninguno` y `salvo` determina qué está prohibido y qué queda permitido.
**Ámbito:** ambos; estricto obligatorio.
**Ambiguo:** «Los agentes no pueden acceder a los registros o modificarlos sin autorización.»
**Corregido:** «Ningún agente puede acceder a los registros ni modificarlos sin autorización.»
**Excepciones:** La doble negación expresiva —`no es infrecuente`— es legítima en flexible si no hay lectura lógica posible.
**Fuente:** [RAE/DPD] sobre negación y doble negación; [Guía panhispánica 2024] para la ambigüedad por alcance.

### S06. Referentes y pronombres inequívocos
**Descripción:** `este`, `aquel`, `el mismo`, `dicho`, `el anterior`, `su` y los pronombres átonos deben tener un antecedente único. Si hay dos candidatos, repite el sustantivo.
**Justificación:** Un referente dudoso obliga a reconstruir la intención y puede atribuir una acción al actor equivocado.
**Ámbito:** ambos.
**Ambiguo:** «El contrato y el anexo se actualizan; su versión anterior se archiva.»
**Corregido:** «El contrato y el anexo se actualizan. La versión anterior del contrato se archiva.»
**Excepciones:** Repetir el sustantivo no es un defecto de estilo en textos técnicos.
**Fuente:** [Guía panhispánica 2024] sobre ambigüedad referencial; [RAE/DPD] sobre el uso de `el mismo` y `dicho`.

### S07. Coma y alcance del modificador
**Descripción:** La coma restrictiva o explicativa cambia el conjunto al que se aplica el enunciado. No separes con coma el sujeto del verbo ni el verbo de su complemento directo.
**Justificación:** `Los empleados que viajan` selecciona un subconjunto; `los empleados, que viajan` presupone que todos viajan.
**Ámbito:** ambos.
**Ambiguo:** «Los operadores, que no hayan firmado, no pueden desplegar.»
**Corregido:** «Los operadores que no hayan firmado no pueden desplegar» (solo ese subconjunto) / «Los operadores no pueden desplegar si no han firmado» (condición explícita).
**Excepciones:** El inciso explicativo es legítimo cuando el conjunto es único y conocido; se conserva con coma.
**Fuente:** [RAE/DPD] sobre la coma y las oraciones de relativo; [Guía panhispánica 2024].

### S09. Verbo frente a nominalización
**Descripción:** Sustituye la nominalización por el verbo que oculta cuando la acción tiene actor: «realiza la validación de» → «valida», «procede a la eliminación de» → «elimina». Conserva la nominalización cuando nombra un concepto estable del dominio —«la validación de entrada es obligatoria»— o cuando el actor no existe.
**Justificación:** La nominalización borra al actor y disfraza la acción de cosa; el lector deja de saber quién hace qué y cuándo.
**Ámbito:** estricto obligatorio; flexible cuando la nominalización es el término del dominio y está en el glosario.
**Incorrecto:** «El sistema procede a la realización de la comprobación de los permisos del usuario.»
**Corregido:** «El sistema comprueba los permisos del usuario.»
**Excepciones:** Si la nominalización es el término del glosario, se conserva y se glosa el verbo equivalente.
**Fuente:** [Guía panhispánica 2024], gramática de la claridad; [ASD-STE100-I9] para el verbo directo.

### S10. Voz activa cuando el actor importa
**Descripción:** En una instrucción o un requisito, elige la voz que nombra a quien ejecuta: «El agente envía la solicitud» frente a «La solicitud es enviada». La pasiva se conserva cuando el actor se desconoce, es irrelevante o el texto la impone.
**Justificación:** La voz activa reparte la responsabilidad; la pasiva sin actor deja la acción sin dueño, y en un contrato el dueño es la mitad del enunciado.
**Ámbito:** estricto obligatorio en instrucciones y requisitos; flexible como dirección.
**Incorrecto:** «El fichero es validado y, si falla, es eliminado.»
**Corregido:** «El servicio valida el fichero y, si no pasa la validación, lo elimina.»
**Excepciones:** El «se» impersonal es legítimo cuando de verdad nadie específico ejecuta: «Se registran los intentos». Si después aparece un responsable, se explicita.
**Fuente:** [ASD-STE100-I9] para la voz activa en procedimientos; [RAE/DPD] sobre la pasiva refleja y el `se` impersonal.

### S08. Sin telegráfico
**Descripción:** No comprimas el texto hasta eliminar artículos, preposiciones o verbos que el lector necesita para reconstruir la estructura. La claridad no es un telegrama.
**Justificación:** La omisión de categorías gramaticales ahorra palabras y multiplica lecturas; el español técnico no gana nada con imitar el inglés telegráfico.
**Ámbito:** flexible obligatorio; estricto como dirección.
**Incorrecto:** «Validar entrada, comprobar permisos, eliminar fichero si error.»
**Corregido:** «Valida la entrada. Comprueba los permisos. Si hay un error, elimina el fichero.»
**Excepciones:** Los títulos, las tablas y las listas de campos pueden usar sintagmas nominales sin verbo.
**Fuente:** [ASD-STE100-I9] para no elidir; [Guía panhispánica 2024] para claridad sin empobrecimiento.

---

---

## O. Lógica y operación

### O01. Condición necesaria frente a suficiente
**Descripción:** Distingue si una condición es necesaria —sin ella no se puede—, suficiente —con ella basta— o ambas. No presentes una como la otra.
**Justificación:** La diferencia decide si falta un paso adicional y si el procedimiento es seguro.
**Ámbito:** estricto obligatorio; flexible cuando la afirmación lógica se conserva.
**Ambiguo:** «Para desplegar es necesario que pasen las pruebas, así que basta con que pasen.»
**Corregido:** «Que las pruebas pasen es condición necesaria para desplegar. El original no aclara si es suficiente.»
**Excepciones:** Ninguna: si el original no lo aclara, se señala.
**Fuente:** [diseño propio] para la explicitación operativa; [Guía panhispánica 2024] para la precisión del enunciado.

### O02. Modalidad diferenciada
**Descripción:** No intercambies obligación, prohibición, permiso, recomendación y capacidad. `No debe X` es ambiguo entre prohibición y ausencia de obligación; `debería` no es `debe`.
**Justificación:** Cada modalidad produce una conducta distinta y un incumplimiento distinto.
**Ámbito:** ambos; estricto obligatorio.
**Incorrecto:** «El sistema no debe enviar el correo de bienvenida.»
**Corregido:** «El sistema tiene prohibido enviar el correo de bienvenida» / «El sistema no está obligado a enviar el correo de bienvenida.»
**Excepciones:** Ninguna en estricto; en flexible se resuelve por contexto y se declara.
**Fuente:** [RAE/DPD] para `deber`, `poder` y `debería`; [diseño propio] para la tabla de `references/terminologia.md`.

### O03. Excepciones y su alcance
**Descripción:** Toda excepción declara a qué regla afecta, a quién o qué excluye y en qué condiciones. No la presentes como un caso más de la regla general.
**Justificación:** Una excepción sin alcance se aplica de más o de menos, y la regla general deja de ser verificable.
**Ámbito:** ambos; estricto obligatorio.
**Ambiguo:** «Los usuarios pueden exportar sus datos, salvo los de la cuenta de servicio.»
**Corregido:** «Los usuarios pueden exportar sus datos. Queda excluida la cuenta de servicio.»
**Excepciones:** Si la excepción es una lista cerrada, se enumera y se dice que es cerrada.
**Fuente:** [BOE técnica normativa] para el orden general-excepcional; [Guía panhispánica 2024] para la ambigüedad.

### O04. Hecho, hipótesis, causa y atribución
**Descripción:** No conviertas una posibilidad en un hecho ni una correlación en una causa. Distingue lo afirmado de lo inferido y di quién lo afirma. `podría` no autoriza a escribir `ha ocurrido por`.
**Justificación:** Una hipótesis presentada como hecho produce diagnósticos falsos y decisiones irreversibles.
**Ámbito:** ambos.
**Ambiguo:** «El aumento de errores podría deberse a la nueva versión.»
**Corregido:** «Es posible que el aumento de errores se deba a la nueva versión. La nueva versión podría ser la causa.»
**Excepciones:** Si una fuente establece la causa, se atribuye: «Según el registro del servicio, el fallo se debió a...».
**Fuente:** [Guía panhispánica 2024] sobre presuposición e implicatura; [RAE/DPD] sobre `podría` y la expresión de la probabilidad.

### O05. Cuantificadores y alcance
**Descripción:** `todos`, `ninguno`, `alguno`, `al menos`, `como máximo`, `más de` y `entre` delimitan el conjunto y el límite. No los sustituyas por `varios` ni por `los` sin conservar el alcance.
**Justificación:** Un cuantificador cambiado altera qué casos cumplen el requisito y cuántos se verifican.
**Ámbito:** estricto obligatorio.
**Incorrecto:** «El sistema admite varios intentos» (el original fijaba «como máximo tres»).
**Corregido:** «El sistema admite como máximo tres intentos.»
**Excepciones:** La imprecisión deliberada se marca como tal; no se convierte en cifra.
**Fuente:** [diseño propio] para el control operativo; [Guía panhispánica 2024] sobre vaguedad.

### O06. Contradicciones e incompatibilidades
**Descripción:** Si dos requisitos, dos plazos o dos condiciones no pueden cumplirse a la vez, señálalo. No elijas uno, no los armonices por tu cuenta y no los suavices para que parezcan compatibles.
**Justificación:** Resolver una contradicción sin autoridad produce un sistema que incumple al menos uno de los requisitos originales.
**Ámbito:** estricto obligatorio; flexible cuando la contradicción es solo aparente y el contexto la resuelve.
**Incorrecto (armonizado en silencio):** «La copia se conserva 90 días y se destruye a los 30» → «La copia se conserva 30 días.»
**Corregido:** Se conservan ambos enunciados y se añade: «Los dos requisitos son incompatibles: 90 días de conservación frente a 30 de destrucción. Requiere decisión del autor.»
**Excepciones:** Una contradicción aparente que el glosario o el contrato resuelven se declara resuelta y se cita la fuente.
**Fuente:** [Guía panhispánica 2024], categoría de contradicción; [BOE técnica normativa] para la coherencia del enunciado.

---

## I. Información implícita

### I01. Presuposiciones e implicaturas
**Descripción:** Detecta lo que el texto da por sabido sin afirmarlo —que existe un responsable, que hay un plazo, que alguien autoriza— y hazlo explícito o márcalo como pendiente.
**Justificación:** Una presuposición no verificada se convierte en un requisito fantasma que nadie ha aprobado.
**Ámbito:** ambos; estricto obligatorio.
**Ambiguo:** «El responsable aprueba la excepción antes del despliegue.» (No se ha definido quién es el responsable ni qué excepción.)
**Corregido:** «\<Rol responsable\> aprueba la excepción \<identificador de la excepción\> antes del despliegue», con la pregunta por el rol y el alcance.
**Excepciones:** Una presuposición compartida por el documento y su glosario se conserva y se remite.
**Fuente:** [Guía panhispánica 2024], categorías de presuposición e implicatura.

### I02. Eufemismos y atenuación de obligaciones
**Descripción:** `conviene`, `sería deseable`, `se sugiere`, `en la medida de lo posible` y `si es viable` atenúan una obligación o una prohibición. No los uses para suavizar lo que el original imponía, ni los endurezcas cuando el original recomendaba.
**Justificación:** La atenuación cambia la fuerza del enunciado sin decirlo, y con ella la responsabilidad de cumplirlo.
**Ámbito:** ambos.
**Incorrecto:** «Se sugiere que el operador no modifique la configuración en producción» (el original decía «tiene prohibido»).
**Corregido:** «El operador tiene prohibido modificar la configuración en producción.»
**Excepciones:** La recomendación explícita es legítima: «Se recomienda...» cuando el original recomienda.
**Fuente:** [Guía panhispánica 2024], categoría de eufemismo; [RAE/DPD] sobre perífrasis de obligación.

### I03. Redundancias sin contenido
**Descripción:** Elimina solo la repetición que no añade restricción, dato ni alcance: «siempre y en todo momento», «completamente vacío», «a nivel de sistema» cuando la oración ya lo fija. Antes de retirar una fórmula, comprueba si encadena una condición o un sujeto.
**Justificación:** La redundancia sin contenido multiplica la longitud y dispara la divergencia cuando una de las dos formas es más débil que la otra; pero algunas parecen redundantes y fijan un matiz: «a nivel de sistema» a veces delimita el alcance.
**Ámbito:** estricto preferente; flexible cuando la repetición no oscurece.
**Incorrecto:** «El servicio debe reiniciarse siempre y en todo momento tras un fallo completo.» (La oración ya fija cuándo y la fórmula no añade.)
**Corregido:** «El servicio debe reiniciarse tras un fallo completo.»
**Excepciones:** Si las dos formas difieren en alcance —«no funciona» frente a «no funciona a nivel de sistema»—, conserva la más fuerte y declara qué retiraste.
**Fuente:** [Guía panhispánica 2024], categoría de redundancia; [diseño propio] para la prueba de la forma más débil.

### I04. Expresión de datos y unidades
**Descripción:** Conserva cifra con su unidad, fecha con su formato y límite con su operador —como máximo, al menos, mayor que— tal como están; en un texto técnico el dato sin unidad ni formato no es dato. No conviertas unidades ni reescribas fechas en otra convención sin decisión del autor.
**Justificación:** Un límite convertido («30 días → un mes») introduce una equivalencia aproximada; una fecha reescrita puede cambiar una zona horaria o una convención de formato local.
**Ámbito:** ambos; estricto obligatorio.
**Incorrecto:** «El sistema conserva los registros un mes» (el original decía «durante 30 días»).
**Corregido:** «El sistema conserva los registros durante 30 días» (sin cambio, o convertido solo con decisión del autor y declarada la conversión).
**Excepciones:** La convención de formato de fechas del proyecto —su guía de estilo— manda sobre esta regla. Si el proyecto fija ISO 8601, aplica su formato y decláralo.
**Fuente:** [Guía panhispánica 2024], precisión de datos; [BOE técnica normativa] para la exigencia de exactitud.

---

## D. Organización documental

### D01. Un tema por sección, una idea por enunciado
**Descripción:** Cada sección trata un tema; cada párrafo, un enunciado; cada enunciado, una idea. Ordena de lo general a lo particular y de lo normal a lo excepcional.
**Justificación:** La mezcla de temas impide citar, verificar y mantener el texto por partes.
**Ámbito:** flexible obligatorio; estricto como dirección.
**Incorrecto:** Un apartado «Consideraciones» que reúne plazos, responsables, excepciones y formato.
**Corregido:** Secciones «Plazos», «Responsables», «Excepciones» y «Formato», cada una con su contenido.
**Excepciones:** Un resumen ejecutivo puede recorrer varios temas si remite a las secciones que los desarrollan.
**Fuente:** [BOE técnica normativa] para artículo, párrafo y enunciado; [Guía panhispánica 2024] para el párrafo largo.

### D02. Enumeraciones homogéneas y concordantes
**Descripción:** Los elementos de una enumeración pertenecen a la misma categoría gramatical y al mismo nivel lógico; el verbo y los determinantes concuerdan con el conjunto.
**Justificación:** Una lista que mezcla acciones, condiciones y sustantivos no se puede ejecutar ni verificar como lista.
**Ámbito:** ambos.
**Incorrecto:** «El agente debe: validar la entrada, que los permisos sean correctos y el fichero temporal.»
**Corregido:** «El agente debe: validar la entrada, comprobar los permisos y eliminar el fichero temporal.»
**Excepciones:** Una tabla puede mezclar tipos si cada columna declara el suyo.
**Fuente:** [BOE técnica normativa] para enumeraciones homogéneas; [RAE/DPD] para la concordancia.

### D03. Referencias estables y elementos protegidos
**Descripción:** Los identificadores de requisitos, los nombres de campos, las rutas, los comandos, los bloques de código y las citas se reproducen literalmente y se referencian siempre igual. No se reformulan ni se «mejoran» salvo autorización expresa del encargo.
**Justificación:** Cambiar un identificador rompe la trazabilidad; cambiar un comando o un nombre de campo rompe la ejecución.
**Ámbito:** ambos.
**Incorrecto:** Reescribir `POST /v1/orders` como «el envío de pedidos» o `order_id` como «identificador del pedido» dentro del texto que describe el contrato.
**Corregido:** «El cliente envía `POST /v1/orders` con el campo `order_id`.»
**Excepciones:** Se puede añadir una glosa en prosa fuera del elemento protegido, sin sustituirlo.
**Fuente:** [diseño propio] para el trabajo entre agentes; [Guía panhispánica 2024] para la cita literal.

---

## Cobertura y límites del catálogo

- Cubre los cinco dominios del encargo. No cubre ortografía general, morfosintaxis no relacionada con la claridad ni estilo literario.
- Las reglas `L05`, `I01` y `O06` señalan problemas que a menudo no se resuelven sin el autor: el catálogo no sustituye esa decisión.
- El catálogo no es una norma certificable. Ninguna combinación de reglas garantiza que todos los lectores interpreten igual; reduce la probabilidad de divergencia.
- Si el proyecto tiene glosario o guía de estilo, sus términos y decisiones prevalecen. La divergencia se declara.
