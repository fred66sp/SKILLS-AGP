---
name: code-review
description: "Revisa los cambios desde un punto fijo (commit, rama, tag o merge-base) en dos ejes separados: Standards (¿sigue el código los estándares documentados del repositorio y el baseline de smells de Fowler?) y Spec (¿cumple los requisitos de la spec de origen?). Lanza ambos ejes en subagentes en paralelo con contexto nuevo, cita cada hallazgo y presenta un informe sin fusionar ejes, con peor hallazgo por eje. Úsala cuando pidas revisar una rama, un PR, cambios en curso o «revisa desde X». No la uses para cazar bugs de ejecución, para probar comportamiento (software-testing), para auditar seguridad (security-engineering) ni para revisar todo el código base sin un diff."
metadata:
  version: "0.1.0"
---

# Revisión de código en dos ejes

Revisa el diff entre el árbol de trabajo y un punto fijo que indique la persona a lo largo de dos ejes deliberadamente separados:

- **Standards**: ¿el código sigue los estándares documentados del repositorio?
- **Spec**: ¿el código implementa fielmente la spec o el issue de origen?

Cada eje corre en un **subagente en paralelo con contexto nuevo** para que ninguno contamine el razonamiento del otro; esta skill agrega sus informes. Un cambio puede aprobar un eje y suspender el otro, así que no se fusionan.

## Invariantes (no negociables)

1. No lances ningún subagente hasta que el punto fijo resuelva y el diff no esté vacío. Una ref mala o un diff vacío falla aquí, delante de la persona, con un mensaje claro.
2. Si la persona no indica punto fijo, pídelo; no lo adivines.
3. Ejes separados: `## Standards` y `## Spec`. No fusiones, no reordenes y no elijas un ganador único entre ejes.
4. Cada hallazgo lleva su cita: regla del repositorio (fichero y regla) y ruta, nombre del smell y hunk citado, o línea de la spec. Sin cita, no se reporta.
5. La spec solo se lee, no se inventa. Si no hay spec, no lanzas el subagente de Spec; el informe dice «sin spec» y no infiere requisitos del código.
6. El estándar documentado del repositorio siempre sobrescribe al baseline de smells. Los smells son siempre juicio («posible Feature Envy»), nunca violación dura. Se omite lo que el tooling ya fuerza (linter, formateador, compilador).
7. Los subagentes trabajan con contexto nuevo y en paralelo. Su encargo les prohíbe invocar de nuevo esta skill o lanzar más subagentes.
8. No edites código, no hagas commits ni ejecutes la suite: revisar no es arreglar ni verificar.
9. El informe cierra con una línea de recuento por eje y el peor hallazgo de cada eje, sin compararlos entre sí.

## Procedimiento

**Paso 1: Fijar el punto fijo**

1. Toma como punto fijo lo que indique la persona (SHA, rama, tag, `main`, `HEAD~5`, etc.). Si no lo indica, pregunta cuál es y detente.
2. Recopila el alcance antes de nada:

```bash
git rev-parse --verify <ref>^{commit}
git diff --merge-base <ref> --stat
git diff --merge-base <ref>
git ls-files --others --exclude-standard
git log <ref>..HEAD --oneline
```

3. Comprueba que la ref resuelve y que el diff no está vacío (cuentan también los no rastreados no ignorados). Si alguna comprobación falla, informa del motivo y termina aquí; no lances subagentes.
4. Los no rastreados se incluyen en el alcance: léelos si son texto y pásalos como añadidos en el diff. Declara si algún fichero binario no se ha podido revisar.

**Paso 2: Identificar la spec**

Busca la spec de origen en este orden:

1. Referencias en los mensajes de commit (`#123`, `Closes #45`, `!67`, etc.), resueltas con el mecanismo de seguimiento que tenga el repositorio.
2. Una ruta que la persona haya pasado como argumento.
3. Un fichero de spec bajo `docs/`, `specs/` o `.scratch/` que coincida con la rama o la feature.
4. Si no aparece, pregunta a la persona dónde está. Si dice que no existe, el eje Spec se omite y el informe escribe «sin spec».

**Paso 3: Identificar los estándares documentados**

1. Busca en el repositorio los ficheros que documentan cómo debe escribirse el código. Si existen `CONTRIBUTING.md` o `CODING_STANDARDS.md`, deben estar en la lista; mira también `AGENTS.md`, guías de estilo, `docs/` de convenciones y configuración de linters o formateadores.
2. Lee `references/olores-de-codigo.md` y añade el baseline completo de los 12 smells de Fowler. Está siempre presente aunque el repositorio no documente nada.
3. El repositorio manda: donde un estándar documentado avala algo que el baseline marcaría, suprime el smell. Omite lo que ya fuerza el tooling.

**Paso 4: Lanzar los subagentes en paralelo**

1. Lee `references/prompts-subagentes.md` y rellena las dos plantillas. Lanza las dos llamadas de subagente juntas, en primer plano, y espera sus informes.
2. Al subagente de **Standards** pásale: los comandos del diff, la lista de commits, la lista de ficheros de estándares encontrada y el baseline de smells pegado en su totalidad (no tiene acceso a las referencias de esta skill).
3. Al subagente de **Spec** pásale: los comandos del diff, la lista de commits y la ruta o el contenido de la spec. Lánzalo solo si hay spec.
4. Ambos encargos incluyen la advertencia de no invocar de nuevo esta skill ni lanzar más subagentes, y la exigencia de citar cada hallazgo.
5. Si el entorno no permite subagentes, haz dos pasadas separadas y declara la limitación; no simules independencia.

**Paso 5: Agregar**

1. Presenta los dos informes bajo `## Standards` y `## Spec`, tal cual o limpiamente formateados. No fusiones ni reordenes hallazgos.
2. Si no hubo spec, `## Spec` dice «Sin spec: no se evalúa este eje» y no lista requisitos inventados.
3. Cierra con una sola línea de resumen: total de hallazgos por eje y el peor hallazgo de cada eje (si lo hay). No elijas un único peor hallazgo entre ejes.

Plantilla del cierre:

```markdown
## Standards
<hallazgos con cita: regla del repo y ruta, o nombre del smell y hunk>

## Spec
<hallazgos con cita: línea de la spec; o «Sin spec: no se evalúa este eje»>

Resumen: Standards N hallazgos (peor: ...); Spec M hallazgos (peor: ...).
```

## Por qué dos ejes

Un cambio puede aprobar uno y suspender el otro: código que respeta todos los estándares pero implementa lo que no era (Standards pasa, Spec falla), o código que cumple exactamente el issue pero rompe las convenciones del proyecto (Spec pasa, Standards falla). Informarlos por separado evita que un eje que pasa oculte al que falla.

## Precedencia

- `software-testing` posee el método de prueba y el diseño de casos; las skills de verificación por lenguaje (`go-testing-and-verification`, `typescript-testing-and-verification`, `javascript-testing-and-verification`, `python-testing-and-verification`) poseen el runner y la puerta del lenguaje. Esta skill no ejecuta la suite ni sustituye sus resultados: revisa el diff contra estándares y spec.
- `security-engineering` posee el análisis de amenazas y la auditoría de seguridad. Un hallazgo de seguridad se deriva a esa skill; esta revisión no certifica seguridad.
- Las skills de estilo idiomático (`go-idiomatic-style`, `typescript-idiomatic-style`, `javascript-idiomatic-style`, `python-idiomatic-style`) poseen las convenciones de su lenguaje; si el repositorio las documenta, son fuente del eje Standards.
- Revisar no autoriza a modificar el código ni a hacer commits. Informar de un hallazgo no es arreglarlo.

## Manejo de errores

- **La ref no resuelve:** muestra el error de `git rev-parse`, pide una ref válida y detente. No lances subagentes.
- **Diff vacío:** dilo y detente; no hay nada que revisar.
- **Sin spec:** omite el subagente de Spec, escribe «sin spec» en el informe y no completes requisitos por tu cuenta.
- **Un subagente falla o devuelve algo sin citas:** declara el fallo bajo su eje; no inventes ni rellenes sus hallazgos.
- **Sin estándares documentados:** el eje Standards funciona solo con el baseline de smells y lo declara.
- **Ficheros no rastreados grandes o binarios:** resúmelos por nombre; declara lo que no se ha podido revisar.

## Referencias

- `references/olores-de-codigo.md`: los 12 smells del baseline con qué es cada uno y cómo arreglarlo. Se lee antes de lanzar el subagente de Standards y se pega entero en su encargo.
- `references/prompts-subagentes.md`: plantillas de encargo para los subagentes de Standards y Spec.
- `references/fuentes.md`: procedencia, inspiración y límites; no se lee para revisar.
