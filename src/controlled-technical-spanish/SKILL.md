---
name: controlled-technical-spanish
description: "Escribe, revisa y desambigua textos técnicos en español controlando la modalidad, el alcance de las negaciones y la fidelidad semántica. Dos modos: estricto para instrucciones operativas, requisitos, contratos, procedimientos y comunicaciones entre agentes; flexible para documentación, README, ADR e informes. Tres formatos de salida —reescritura, auditoría y comparación— y un anexo de ambigüedades que requieren decisión del autor. Úsala al redactar o revisar prompts, AGENTS.md, SKILL.md, requisitos funcionales y no funcionales, criterios de aceptación, contratos de herramientas, mensajes de error, informes de ejecución y decisiones de arquitectura. No la uses para textos literarios, creativos, publicitarios o persuasivos, ni para corregir únicamente ortografía o estilo general."
metadata:
  version: "0.1.0"
---

# Español técnico controlado

Un texto técnico se lee para actuar: ejecutar un paso, aprobar un requisito, implementar un contrato o verificar un resultado. La claridad no consiste en escribir menos, sino en que cada lector autorizado obtenga la misma interpretación operativa. La precisión lingüística y la fidelidad al original son dos restricciones distintas: esta skill mejora la primera sin tocar el significado del segundo.

Esta skill posee la forma del texto técnico: precisión léxica, estructura sintáctica, modalidad, alcance lógico y organización documental. No posee los hechos, las decisiones de producto ni los requisitos: no los crea, no los completa y no los corrige. Tampoco sustituye a un revisor humano ni certifica que un texto sea inequívoco para cualquier agente.

## Propósito y límites

**Sirve para** prompts y AGENTS.md, SKILL.md, comunicaciones entre agentes, requisitos funcionales y no funcionales, criterios de aceptación, contratos de herramientas y protocolos, procedimientos, mensajes de error, informes de ejecución y verificación, documentación técnica y decisiones de arquitectura.

**No sirve para** textos literarios, creativos, publicitarios o persuasivos, donde la riqueza expresiva, la ambigüedad deliberada o la seducción son parte del objetivo.

**No decide** qué requisitos debe tener un sistema, qué arquitectura es correcta, qué documento necesita un proyecto, ni qué hacer ante un conflicto de negocio. Si el encargo mezcla rediseñar el contenido con redactarlo, se separan: primero se acuerda el contenido, después se edita la forma.

## Los dos modos

| | Estricto | Flexible |
|---|---|---|
| **Cuándo** | Instrucciones operativas, requisitos, criterios de aceptación, contratos, procedimientos, prompts, comunicación entre agentes | Documentación, README, ADR, informes, guías, descripciones técnicas |
| **Consecuencia del error** | Una interpretación incorrecta cambia lo que se ejecuta, se aprueba o se verifica | Una interpretación incorrecta obliga a releer, pero no cambia una acción |
| **Prioriza** | Actor inequívoco, acciones concretas, condiciones explícitas, terminología estable, modalidad diferenciada, orden de ejecución, alcance de negaciones y excepciones, resultado esperado | Claridad, precisión, consistencia y legibilidad sin perder la riqueza del español |
| **Qué no hace** | No telegrafía, no elimina matices, no convierte prosa en pseudocódigo | No aplasta el ritmo, no impone frases mínimas, no produce texto artificial |

Los dos modos preservan íntegramente el significado. La diferencia está en cuánta explicitud se exige, no en cuánta verdad se conserva. Ante un texto híbrido —un README con instrucciones de instalación—, el modo se decide por fragmento: las instrucciones van en estricto, la explicación que las rodea en flexible.

## Flujo de trabajo

**Paso 1: Situar el texto.** Identifica propósito, destinatario, canal y consecuencia de una mala interpretación. Sin esto no hay modo ni criterio de intervención.

**Paso 2: Elegir modo.** Aplica la tabla anterior. Si el fragmento mezcla registros, marca el modo por fragmento y decláralo en la entrega.

**Paso 3: Comprender el original.** Antes de tocar una frase, formula qué obliga, qué permite, qué prohíbe, qué condiciona, qué ordena y qué afirma. Si no puedes formularlo, no lo has entendido: no lo reescribas.

**Paso 4: Detectar.** Recorre el texto con `references/reglas.md` y anota, sin corregir todavía, los identificadores aplicables, las ambigüedades y los posibles incumplimientos de las invariantes. Clasifica cada ambigüedad en una de las tres clases del anexo.

**Paso 5: Determinar el límite.** Decide qué se puede resolver sin alterar el significado y qué exige decisión del autor. La regla es simple: si dos correcciones posibles producen lecturas operativas distintas, no elijas; informa.

**Paso 6: Reescribir lo necesario.** No reescribas por reescribir. Cambia solo lo que elimina una ambigüedad, una inconsistencia o una infracción de las reglas aplicables. Si el texto ya es adecuado, no se toca.

**Paso 7: Contrastar.** Compara la propuesta con el original frase a frase: actores, obligaciones, permisos, prohibiciones, condiciones, excepciones, orden, cifras, negaciones y elementos protegidos. Cualquier diferencia no declarada es un defecto.

**Paso 8: Entregar.** Presenta el resultado en el formato pedido y comunica las ambigüedades que quedan en el anexo. Declara lo que no has podido verificar.

## Invariantes

1. **La fidelidad semántica es una restricción dura.** Una reescritura nunca añade requisitos, elimina restricciones, cambia obligaciones por recomendaciones, convierte permisos en obligaciones, altera condiciones o excepciones, modifica el orden significativo de ejecución, convierte hipótesis en hechos, resuelve decisiones del autor ni introduce causas o efectos no establecidos.
2. **Los elementos protegidos se conservan literalmente** salvo autorización expresa del encargo: bloques de código, comandos y argumentos, identificadores técnicos, nombres de funciones y variables, rutas, URL, expresiones regulares, nombres y valores de campos JSON, enumeraciones, esquemas y contratos de datos, citas textuales, identificadores de requisitos y referencias normativas. Solo se mejora el texto que los rodea.
3. **Lo adecuado no se modifica.** Si el texto cumple su función, se entrega sin cambios y se explica por qué. Reescribir para justificar la intervención es un defecto, no una mejora.
4. **No se inventan decisiones.** Una ambigüedad que exige criterio del autor se señala con la aclaración mínima necesaria; no se rellena con plazos, umbrales, criterios ni autorizaciones plausibles.
5. **Una operación por encargo:** reescribir, auditar o comparar. Una auditoría no modifica el texto; una comparación no sustituye la decisión de quien encarga.
6. **El modo se declara.** Si no se puede determinar, se elige el más conservador y se dice.
7. **La brevedad no es el objetivo.** La longitud es un indicador, nunca una prueba. No se imponen umbrales rígidos de palabras: la morfología del español produce frases más largas que el inglés sin perder claridad.
8. **El registro del original manda.** En estricto no se telegrafía; en flexible no se aplana el ritmo ni se elimina vocabulario preciso por parecer culto.
9. **La convención del proyecto gana.** Glosario, guía de estilo, contrato de API, plantilla o norma del dominio prevalecen sobre esta skill. El conflicto se declara; no se resuelve en silencio.
10. **Ninguna regla se aplica mecánicamente.** Si una corrección mejora la forma pero cambia el significado, se incumple la regla, no la fidelidad.
11. **Toda intervención se puede nombrar** con el identificador de la regla aplicada. Sin trazabilidad, la revisión no es verificable.
12. **No se añaden ejemplos, justificaciones ni información ausente.** «Quedaría más claro con un ejemplo» no autoriza a inventarlo.
13. **Un texto legal, normativo o certificado se edita solo en forma.** Cualquier cambio de significado lo aprueba su responsable; si no lo hay, se entrega como propuesta.
14. **Una reescritura reduce ambigüedad; no garantiza interpretación única.** No se afirma lo contrario en ninguna entrega.
15. **La entrega distingue hecho verificado, inferencia y decisión pendiente.** No se presenta como resuelto lo que sigue abierto.

## Errores y paradas

- **Texto legal, normativo, certificado o sujeto a aprobación:** edita solo la forma. Si un cambio de redacción altera el alcance jurídico, detente y preséntalo como propuesta.
- **El encargo mezcla rediseño con redacción:** separa las dos operaciones. No cambies un requisito para que la frase quede mejor.
- **La ambigüedad exige decisión del autor:** no la resuelvas. Entrega la reescritura con el hueco marcado y el anexo con la pregunta mínima.
- **El texto ya es adecuado:** dilo y no lo toques. Explica qué criterios cumple.
- **Dos correcciones posibles cambian la lectura operativa:** no elijas por preferencia estilística. Informa de ambas.
- **Un elemento protegido es ambiguo** —un nombre de campo, un código de error, una ruta—: no lo cambies. Señálalo y deja la decisión a quien lo define.
- **El dominio introduce términos propios sin glosario:** no los sustituyas por sinónimos «más claros». Pide o propón el glosario conforme a `references/terminologia.md`.
- **El texto no está en español:** no lo traduzcas salvo encargo explícito. Esta skill controla la redacción en español, no la traducción.
- **No hay acceso al original completo** —solo un fragmento—: no infieras el contexto que falta. Marca las referencias que no puedes comprobar.

## Formatos de entrega

**Reescritura** (predeterminado): el texto corregido, sin preámbulos ni explicación inline. Si hay ambigüedades relevantes no resueltas, se añade después el anexo, separado y explícito. No se mezcla la propuesta con comentarios que el lector deba borrar. Si la propuesta es «sin cambios», el porqué también viaja separado —como nota breve tras el texto o en el anexo—, nunca inline: la invariante 3 exige explicar por qué, y esta sección exige donde no va la explicación.

**Auditoría**: no modifica el texto. Por fragmento: identificador de la regla aplicable, problema detectado, consecuencia interpretativa posible y propuesta si procede. La ausencia de problema también se declara cuando el fragmento es correcto.

**Comparación**: original y propuesta enfrentados, reglas aplicadas y decisiones de conservación semántica. No se afirma que la propuesta garantice una interpretación correcta por todos los agentes.

**Anexo de ambigüedades pendientes.** Obligatorio si queda alguna. Clasifica cada una:

1. **Resoluble por redacción:** la propia frase contiene la información; basta reformularla.
2. **Resoluble por el contexto disponible:** el documento, el glosario o el contrato permiten decidir sin consultar.
3. **Requiere decisión del autor:** falta un criterio que esta skill no puede inventar. Se formula la pregunta mínima, se indica la consecuencia de cada opción y se deja el hueco marcado.

```text
Ambigüedades pendientes: <ninguna | lista>
- Fragmento: «...»
  Clase: redacción | contexto | autor
  Qué falta: <criterio, plazo, umbral, responsable o alcance>
  Consecuencia: <qué cambia según la respuesta>
  Pregunta mínima: <una sola, cerrada>
```

## Referencias

- [reglas](references/reglas.md): catálogo de 29 reglas con identificadores estables por dominio —léxico, sintáctico, lógico-operativo, informativo y documental—, con ámbito, ejemplos y fuente etiquetada. Se abre en el paso 4 y se consulta por identificador en los pasos 6 y 7.
- [terminologia](references/terminologia.md): tabla de modalidad del español técnico, formas ambiguas que se evitan y reglas de reemplazo con su fuente. Se abre en el paso 4 cuando el texto contiene obligaciones, permisos, prohibiciones, recomendaciones, capacidades o probabilidades, y cuando el dominio introduce términos propios.
- [antes-despues](examples/antes-despues.md): doce casos prácticos, incluidos los negativos —el caso 12 reúne cuatro contraejemplos—, con reglas aplicadas y nota de conservación semántica. Se abre para calibrar el nivel de intervención o para resolver un caso dudoso por analogía.

## Atribución

Inspirado en [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (Dustin Yuchen Teng, 2026, MIT); principios públicos de ASD-STE100 Issue 9 (ASD/STEMG) citados como categorías, sin reproducir la norma. Las reglas de este paquete están adaptadas al español y al trabajo entre agentes; no son una traducción de la norma ni certifican su cumplimiento.
