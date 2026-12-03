# Casos prácticos: antes y después

Doce casos que cubren los tipos de problema del encargo. No son plantillas para copiar: cada uno muestra qué se cambia, con qué regla y qué se conserva. Los casos 1 a 11 son intervenciones válidas; el 12 reúne correcciones aparentes que rompen el significado y no deben aplicarse.

Cada caso declara el modo, las reglas aplicadas con su identificador de `references/reglas.md` y la nota de conservación semántica. Cuando la ambigüedad no se puede resolver, se muestra el hueco marcado y el anexo, no una decisión inventada.

---

## Caso 1. Instrucciones con múltiples acciones

**Tipo:** instrucción operativa con varias acciones y una condición. **Modo:** estricto.

**Original:**

```text
El agente debe validar la entrada, comprobar que el usuario tiene permisos y, si el fichero existe, eliminar la versión anterior y notificar al responsable.
```

**Propuesta:**

```text
El agente debe validar la entrada. Después debe comprobar que el usuario tiene permisos. Si el fichero existe, el agente debe eliminar la versión anterior y notificar al responsable.
```

**Reglas aplicadas:** S01 (una acción principal por oración), S02 (agente explícito), S03 (condición antes de la acción), S04 (orden de ejecución), O02 (modalidad conservada por acción).

**Conservación semántica:** Se mantienen las cuatro acciones y su orden. La condición sigue afectando a las dos últimas —eliminar y notificar—, no solo a la eliminación. El `debe` del original alcanza a las cuatro acciones; la reescritura lo repite en cada verbo independizado para no convertir la obligación distribuida en una descripción de secuencia. No se añade un actor nuevo: el agente ya era el sujeto. «El responsable» se conserva literal porque el original no lo define; resolverlo exigiría una decisión del autor, no una reescritura.

---

## Caso 2. Sujetos y referentes ambiguos

**Tipo:** referente pronominal con dos candidatos. **Modo:** estricto.

**Original:**

```text
El coordinador revisa el informe del auditor y lo envía al comité. Este debe aprobarlo antes del viernes.
```

**Propuesta:**

```text
El coordinador revisa el informe del auditor y lo envía al comité. El comité debe aprobar el informe antes del viernes.
```

**Reglas aplicadas:** S06 (referentes inequívocos).

**Conservación semántica:** «Este» tenía dos antecedentes posibles —el informe y el comité—. El contexto disponible lo resuelve: la aprobación corresponde al comité, no al documento. Se repite «el informe» en lugar de usar otro pronombre. El plazo —«antes del viernes»— se conserva tal cual; no se convierte en una fecha ni se añade hora.

---

## Caso 3. Terminología inconsistente

**Tipo:** tres nombres para la misma entidad. **Modo:** estricto. **Contexto:** el glosario del proyecto define `solicitud` como la única entidad que viaja del usuario al servicio.

**Original:**

```text
El usuario envía la solicitud al servicio. El servicio valida la petición y registra la instancia con estado `pendiente`.
```

**Propuesta:**

```text
El usuario envía la solicitud al servicio. El servicio valida la solicitud y la registra con estado `pendiente`.
```

**Reglas aplicadas:** L01 (un término por concepto), L06 (términos del dominio), D03 (elementos protegidos).

**Conservación semántica:** `solicitud`, `petición` e `instancia` designaban la misma entidad según el glosario; se conserva el término fijado. El valor `pendiente` se reproduce literalmente. No se altera el orden —validar y después registrar— ni el estado resultante.

---

## Caso 4. Obligaciones, permisos y prohibiciones

**Tipo:** tres modalidades mezcladas. **Modo:** estricto. **Contexto:** el fragmento pertenece a una política de acceso; la última frase está en el apartado «Mejoras recomendadas».

**Original:**

```text
El operador no debe modificar la configuración sin autorización. Los administradores pueden acceder al registro. El sistema debería registrar los intentos.
```

**Propuesta:**

```text
El operador tiene prohibido modificar la configuración sin autorización. Los administradores tienen permiso para acceder al registro. Se recomienda que el sistema registre los intentos.
```

**Reglas aplicadas:** O02 (modalidad diferenciada), L02 (modalidad explícita).

**Conservación semántica:** `no debe` se lee como prohibición y así se escribe; `pueden acceder`, como permiso, porque el documento regula accesos; `debería`, como recomendación, porque su sección no impone cumplimiento. Ninguna modalidad cambia de fuerza. «Sin autorización» se conserva: la prohibición sigue siendo condicional, no absoluta.

---

## Caso 5. Condiciones necesarias y suficientes

**Tipo:** condición necesaria confundida con suficiente. **Modo:** estricto.

**Original:**

```text
Las pruebas deben pasar para desplegar, de modo que, si las pruebas pasan, el despliegue queda autorizado.
```

**Propuesta (ambas afirmaciones conservadas, incompatibilidad señalada):**

```text
Que las pruebas pasen es condición necesaria para desplegar.
Nota de revisión: el original añade que, si las pruebas pasan, el despliegue
queda autorizado. La aprobación del despliegue por las pruebas es una
inferencia que la condición necesaria no sostiene; y si el procedimiento
exige además la aprobación del responsable, las dos lecturas son
incompatibles. Trátalo como decisión del autor: ver anexo.
```

**Anexo (fragmento):**

```text
- Fragmento: «de modo que, si las pruebas pasan, el despliegue queda autorizado»
  Clase: autor
  Qué falta: si la suficiencia del despliegue por pruebas es la regla que el
  autor quiere, o une de más la redacción de la condición.
  Consecuencia: quién puede desplegar: las pruebas solas, o pruebas más
  aprobación; eliminar la aserción puede revertir un requisito real.
  Pregunta mínima: ¿el despliegue queda autorizado solo con las pruebas, o
  también exige aprobación?
```

**Reglas aplicadas:** O01 (necesario frente a suficiente), O06 (contradicciones e incompatibilidades).

**Conservación semántica:** La propuesta conserva las dos afirmaciones del original y no elimina ninguna: la primera se reescribe como condición necesaria; la segunda se marca como inferencia insostenida y se remite al anexo, pero no se borra. Eliminarla —invocando un procedimiento externo al texto— habría armonizado una posible contradicción contra su regla y habría podido revertir un requisito real del autor. La decisión de suficiencia le corresponde a quien autoriza el despliegue; esta skill solo la marca.

---

## Caso 6. Negaciones y excepciones

**Tipo:** alcance de la negación y excepción. **Modo:** estricto. **Contexto:** política de acceso a registros.

**Original:**

```text
Todos los agentes no pueden acceder a los registros, salvo los auditores.
```

**Propuesta:**

```text
Ningún agente puede acceder a los registros, excepto los auditores.
```

**Reglas aplicadas:** S05 (alcance de la negación), O03 (excepciones y su alcance), O05 (cuantificadores).

**Conservación semántica:** En este contexto de política de acceso, `Todos no pueden` se lee como «ninguno puede», no como «no todos pueden»; la propuesta fija esa lectura con `ninguno`. La excepción sigue siendo la misma y sigue afectando al mismo conjunto. No se añade si los auditores pueden modificar, solo acceder: el original no lo decía.

---

## Caso 7. Incertidumbre y causalidad

**Tipo:** hipótesis presentada como causa. **Modo:** ambos.

**Original:**

```text
El proceso podría haber fallado debido a un problema de conectividad.
```

**Propuesta válida:**

```text
Es posible que el proceso haya fallado. Un problema de conectividad podría ser la causa.
```

**Propuesta inválida —no aplicar—:**

```text
El proceso ha fallado por un problema de conectividad.
```

**Reglas aplicadas:** O04 (hecho, hipótesis, causa y atribución), I01 (presuposiciones).

**Conservación semántica:** El original afirma dos cosas con grados distintos: la posibilidad del fallo y la posibilidad de la causa. La propuesta válida conserva ambos grados y separa la causa de la consecuencia. La inválida convierte la posibilidad en hecho y la causa posible en causa establecida; además, presupone que el fallo ocurrió. Ninguna reescritura puede elevar la certeza del original.

---

## Caso 8. Requisitos contradictorios

**Tipo:** dos requisitos incompatibles. **Modo:** estricto.

**Original:**

```text
R-07: El sistema conserva los registros de auditoría durante 30 días.
R-08: El sistema elimina los registros de auditoría a los 7 días.
```

**Propuesta (sin resolución, el texto no se modifica):**

```text
R-07: El sistema conserva los registros de auditoría durante 30 días.
R-08: El sistema elimina los registros de auditoría a los 7 días.
```

**Anexo (formato reescritura según SKILL.md):**

```text
- Fragmento: «R-07 y R-08 en conjunto»
  Clase: autor
  Qué falta: qué requisito manda si conservar y eliminar choca.
  Consecuencia: un requisito incumplido de los dos; si se armoniza en
  silencio, el requisito descartado desaparece sin decisión.
  Pregunta mínima: ¿la conservación de 30 días prevalece sobre la
  eliminación a los 7, o la eliminación los suprime antes?
```

**Reglas aplicadas:** O06 (contradicciones e incompatibilidades), D03 (identificadores protegidos).

**Conservación semántica:** No se elige un plazo, no se armonizan los requisitos y no se suaviza ninguno. Los identificadores `R-07` y `R-08` se conservan literales y el texto queda tal cual: la incompatibilidad se comunica en el anexo, no dentro de la propuesta. Cualquier cambio de plazo lo decide quien sea responsable de ambos.

---

## Caso 9. Ambigüedad que requiere decisión del autor

**Tipo:** permiso o capacidad, criterio y condición sin definir. **Modo:** estricto.

**Original:**

```text
El agente podrá eliminar los archivos antiguos cuando sea necesario.
```

**Propuesta (huecos marcados):**

```text
El agente <¿tiene permiso para / tiene capacidad para?> eliminar los
archivos que <criterio de antigüedad> cuando <condición que determina la
necesidad>.
```

**Anexo de ambigüedades pendientes:**

```text
- Fragmento: «podrá eliminar»
  Clase: autor
  Qué falta: si la forma expresa permiso o capacidad.
  Consecuencia: el agente puede omitir la eliminación o solo puede hacerlo si
  es técnicamente capaz.
  Pregunta mínima: ¿el agente está autorizado o solo capacitado?

- Fragmento: «archivos antiguos»
  Clase: autor
  Qué falta: el criterio de antigüedad —fecha, plazo o marca del sistema—.
  Consecuencia: se eliminan conjuntos distintos de archivos.
  Pregunta mínima: ¿la antigüedad se mide por fecha fija, por plazo desde la
  creación o por marca del sistema?

- Fragmento: «cuando sea necesario»
  Clase: autor
  Qué falta: qué condición determina la necesidad y quién la evalúa.
  Consecuencia: la eliminación se ejecuta en momentos distintos y bajo
  responsabilidades distintas.
  Pregunta mínima: ¿la necesidad la decide el propio agente al superar un
  umbral, o la decide un operador?
```

**Reglas aplicadas:** L02 (modalidad explícita), L05 (vaguedad sin referente), O02 (modalidad diferenciada).

**Conservación semántica:** No se inventa un plazo de 30 días, ni un umbral de tamaño, ni una autorización. No se elige entre permiso y capacidad. La propuesta conserva el actor, la acción y la estructura condicional, y deja visible lo que el original no dice. Este caso no se puede cerrar sin el autor.

---

## Caso 10. Elementos protegidos intactos

**Tipo:** prosa alrededor de código, ruta, campos JSON y variable. **Modo:** estricto.

**Original:**

```text
El cliente llama a POST /v1/orders enviando {"order_id": "A-1024", "status": "pending"} y si el servidor devuelve 201 el pedido se crea y luego el cliente debe guardar el identificador en la variable orderId para usarlo después.
```

**Propuesta:**

El cliente llama a `POST /v1/orders` con este cuerpo:

```json
{"order_id": "A-1024", "status": "pending"}
```

Si el servidor devuelve `201`, el pedido se crea y después el cliente debe guardar el identificador en la variable `orderId` para usarlo después.

**Reglas aplicadas:** S01 (una acción por oración), S03 (condición antes de la acción), D03 (referencias estables y elementos protegidos).

**Conservación semántica:** La ruta, el método, el cuerpo JSON, el código `201`, los nombres `order_id` y `status`, el valor `A-1024`, el valor `pending` y la variable `orderId` se reproducen sin un solo cambio. Solo se cambia la prosa: la condición va delante y enlaza sus dos efectos —crear y guardar— dentro de la misma rama condicional; partir la frase sin conservar el alcance habría tornado incondicional el guardado. El bloque JSON se separa para que no se confunda con texto editable.

---

## Caso 11. Texto ya adecuado que no se modifica

**Tipo:** requisito correcto. **Modo:** estricto.

**Original:**

```text
R-12. Si el usuario no ha iniciado sesión, el servicio devuelve el código `401` y no crea el pedido.
```

**Propuesta:**

```text
Sin cambios.
```

**Reglas aplicadas:** ninguna. Se comprueba que cumple S01 —las dos acciones son efectos inseparables de la misma respuesta, supuesto de la excepción de la regla—, S02, S03, S05 y D03, y no se toca.

**Conservación semántica:** La condición va antes de la acción, el actor —el servicio— es explícito, el código `401` está protegido y la negación —«no crea»— tiene alcance claro. Partir la oración en dos separaría dos efectos de la misma respuesta y repetiría la condición. Reescribir para justificar la intervención sería un defecto: la invariante 3 del contrato obliga a entregar el texto tal cual y explicar por qué.

---

## Caso 12. Casos negativos: correcciones aparentes que alteran el significado

Estas propuestas parecen más claras y no deben aplicarse. Cada una cambia una dimensión del significado que la reescritura no puede tocar.

### 12a. Permiso convertido en obligación

**Original:**

```text
El agente podrá eliminar los archivos temporales.
```

**Corrección aparente —no aplicar—:**

```text
El agente debe eliminar los archivos temporales.
```

**Reglas que se incumplen:** L02, O02.

**Por qué la corrección aparente lo rompe:** «podrá» concede una facultad; «debe» impone una conducta. La segunda obliga a eliminar siempre, incluso cuando el original permitía no hacerlo. La frase resultante es más directa y dice algo distinto. Si el sentido era permiso, la forma correcta es «tiene permiso para eliminar»; si era obligación, el original estaba mal y el cambio exige confirmación del autor.

### 12b. Posibilidad convertida en hecho y en causa

**Original:**

```text
Es posible que el proceso haya fallado por un problema de conectividad.
```

**Corrección aparente —no aplicar—:**

```text
El proceso ha fallado por un problema de conectividad.
```

**Reglas que se incumplen:** O04, I01.

**Por qué la corrección aparente lo rompe:** Elimina la posibilidad —«es posible que»—, afirma el fallo como hecho y convierte la conectividad en causa establecida. Un informe construido sobre esa frase atribuye responsabilidades y activa remedios que el original no autorizaba. La versión válida separa la posibilidad del fallo y la posibilidad de la causa, como en el caso 7.

### 12c. Prohibición convertida en permiso

**Original:**

```text
El operador no debe reiniciar el servicio durante la migración.
```

**Corrección aparente —no aplicar—:**

```text
El operador puede reiniciar el servicio durante la migración.
```

**Reglas que se incumplen:** O02, S05.

**Por qué la corrección aparente lo rompe:** Alguien leyó «no debe» como ausencia de obligación —«no está obligado»— y lo convirtió en permiso. En este contexto, la lectura más probable era la prohibición, y el resultado invierte la conducta permitida. La ambigüedad se resuelve preguntando, no eligiendo la lectura que produce una frase más corta.

### 12d. Excepción eliminada para abreviar

**Original:**

```text
Todos los agentes deben firmar el registro, excepto los de solo lectura.
```

**Corrección aparente —no aplicar—:**

```text
Todos los agentes deben firmar el registro.
```

**Reglas que se incumplen:** O03, O05.

**Por qué la corrección aparente lo rompe:** La frase es más corta y más rotunda, y amplía la obligación a un conjunto que el original eximía. Un agente de solo lectura pasaría a incumplir un requisito que nunca le aplicaba. La excepción es parte del significado; si se considera innecesaria, lo decide el autor y se declara el cambio.

---

## Qué muestran los doce casos

- La mejora típica separa acciones, explicita el agente, ordena la condición y fija la modalidad; no acorta por acortar.
- Los casos 7, 8 y 9 no se cierran con redacción: la incertidumbre, la contradicción y la ausencia de criterio pertenecen al autor.
- El caso 11 es tan importante como los demás: no intervenir también es una decisión técnica.
- Los casos negativos comparten un patrón: la propuesta elimina una restricción, una excepción o un grado de certeza para ganar claridad aparente.
