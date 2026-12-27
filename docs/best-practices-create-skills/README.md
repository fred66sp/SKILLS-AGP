# Buenas prácticas para crear skills de agente

Esta guía explica cómo escribir skills de nivel profesional para agentes, validarlas con LLM y mantener una ventana de contexto ajustada.

Esta guía es un conjunto concentrado de buenas prácticas para crear skills de agente. Si buscas documentación exhaustiva, consulta [la documentación de Claude](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).

**Referencia estricta:** [agentskills.io](https://agentskills.io/). Esta guía la resume y añade pruebas de validación; la especificación es la que manda.

**Para evaluar si tus skills funcionan bien y evitar regresiones, revisa [skillgrade](https://github.com/mgechev/skillgrade).**

## Estructura de una skill

Toda skill debe seguir esta estructura de directorios:

Texto plano

```
skill-name/
├── SKILL.md              # Obligatorio: metadatos + instrucciones centrales (<500 líneas)
├── scripts/              # Código ejecutable (Python/Bash) diseñado como CLIs minúsculas
├── references/           # Contexto complementario (esquemas, cheatsheets)
└── assets/               # Plantillas o archivos estáticos usados en la salida
```

* **SKILL.md:** actúa como el "cerebro". Úsalo para la navegación y los procedimientos de alto nivel.  
* **references:** enlázalos directamente desde SKILL.md. Mantenlos **a un único nivel de profundidad**.  
* **scripts:** úsalos para operaciones frágiles o repetitivas donde la variación es un error. **No empaquetes aquí código de librería**;

## Optimiza el frontmatter para el descubrimiento

El `name` y la `description` del frontmatter de tu `SKILL.md` son los únicos campos que el agente ve antes de disparar una skill. Si no están optimizados para el descubrimiento y no son lo bastante específicos, tu skill es invisible.

* **Respeta una nomenclatura estricta:** el campo name debe tener entre 1 y 64 caracteres, contener solo letras minúsculas, números y guiones (sin guiones consecutivos) y **debe coincidir exactamente con el nombre del directorio padre** (por ejemplo, name: `angular-testing` debe residir en `angular-testing/SKILL.md`).  
* **Escribe descripciones optimizadas para el disparo:** (máximo 1024 caracteres). Son los únicos metadatos que el agente ve para el enrutamiento. Describe la capacidad en tercera persona e incluye "disparadores negativos".  
  * **Mal:** "React skills." (demasiado vago).
  * **Bien:** "Creates and builds React components using Tailwind CSS. Use when the user wants to update component styles or UI logic. Don't use it for Vue, Svelte, or vanilla CSS projects."

## Divulgación progresiva y gestión de recursos

Mantén una ventana de contexto impecable cargando información solo cuando sea necesario. **SKILL.md** es el "cerebro" de la lógica de alto nivel; delega los detalles en subdirectorios.

* **Mantén SKILL.md ligero:** limita el archivo principal a **\<500 líneas**. Úsalo para la navegación y los procedimientos principales.  
* **Usa subdirectorios planos:** mueve el contexto voluminoso a carpetas estándar. Mantén los archivos exactamente **a un nivel de profundidad** (por ejemplo, `references/schema.md`, no `references/db/v1/schema.md`).  
  * `references/`: documentación de API, cheatsheets, lógica de dominio.  
  * `scripts/`: código ejecutable para tareas deterministas.  
  * `assets/`: plantillas de salida, esquemas JSON, imágenes.  
* **Carga justo a tiempo (JiT):** indica explícitamente al agente cuándo debe leer un archivo. No verá estos recursos hasta que se lo indiques (por ejemplo, *"Consulta `references/auth-flow.md` para los códigos de error concretos"*).  
* **Rutas explícitas:** usa siempre **rutas relativas a la carpeta de la skill** con barras inclinadas (`/`), independientemente del sistema operativo. Pi resuelve una ruta relativa contra el directorio del `SKILL.md`, no contra el directorio de trabajo.

Las skills son para agentes, no para personas. El fin es mantener la ventana de contexto ajustada y evitar un consumo innecesario de tokens. **No crees:**

* **Archivos de documentación:** `README.md`, `CHANGELOG.md` o `INSTALLATION_GUIDE.md`.  
* **Lógica redundante:** si el agente ya resuelve una tarea de forma fiable sin ayuda, elimina la instrucción.  
* **Código de librería:** las skills deben referenciar herramientas existentes o contener scripts minúsculos de un solo propósito. El código de librería de larga vida pertenece a los directorios CLI estándar del repositorio.

## Usa instrucciones procedimentales específicas en lugar de prosa

Crea instrucciones para LLM, no para personas.

* **Usa numeración paso a paso:** define el flujo de trabajo como una secuencia cronológica estricta. Si hay un árbol de decisión, mapéalo con claridad (por ejemplo, *"Paso 2: si necesitas mapas de código fuente, ejecuta `ng build --source-map`. En caso contrario, salta al paso 3."*).  
* **Aporta plantillas concretas:** los agentes hacen coincidencia de patrones excepcionalmente bien. En lugar de gastar párrafos describiendo cómo debería verse una salida JSON, coloca una plantilla en la carpeta assets/ e indica al agente que copie su estructura.  
* **Escribe en imperativo y en tercera persona:** formula las instrucciones como órdenes directas al agente (por ejemplo, *"Extrae el texto..."* en lugar de *"Voy a extraer..."* o *"Deberías extraer..."*).

Sé específico y coherente en cómo referencias los conceptos en los archivos de tu skill.

* **Usa terminología idéntica:** elige un único término para referirte a un concepto concreto.  
* **Especificidad**: usa la terminología más específica y propia del dominio que describes. Por ejemplo, en Angular usa el concepto "template" en lugar de "html", "markup" o "view".

## Incluye scripts deterministas para operaciones repetitivas

No pidas al LLM que escriba lógica de análisis compleja o código repetitivo desde cero cada vez que ejecuta una skill.

* **Delega las tareas frágiles o repetitivas:** si el agente necesita analizar un conjunto de datos complejo o consultar una base de datos concreta, dale un script probado de Python, Bash o Node para ejecutar desde el directorio scripts/.  
* **Gestiona los casos límite con elegancia:** un agente se apoya en la salida estándar (stdout/stderr) para saber si un script ha funcionado. Escribe scripts que devuelvan mensajes de error muy descriptivos y legibles, para que el agente sepa exactamente cómo autocorregirse sin necesidad de intervención del usuario.

## Composición de skills

Puedes componer skills (también conocidas como skills enrutadoras) si quieres incluir una skill de forma condicional o crear una skill compuesta por subskills. Ejemplo:

```
---
name: build-project
description: ...
---

## Descripción general
...

## Objetivos de compilación

### Cliente

Para compilar el cliente en un binario desplegable, consulta [ruta a las skills].

### Servidor

Para compilar el servidor en un binario desplegable, consulta [ruta a la skill].

...
```

## Escribir documentos para agentes

Estas reglas se inspiran en la disciplina `writing-for-agents` de [mattpocock/skills](https://github.com/mattpocock/skills) (MIT) y se adaptan a la especificación de agentskills.io y a la convención de este repositorio.

La documentación para agentes se juzga por cómo cambia el proceso del agente, no por lo que suena bien. Siempre se lee con la misma vara: qué carga añade, qué rama dispara y qué criterio le permite saber cuándo ha terminado.

### Dos cargas

- **Carga de contexto:** lo que ocupa la ventana del agente en cada turno —descripciones de skills, líneas de `AGENTS.md`, cualquier documento que se lee siempre—. Se paga aunque no se use.
- **Carga cognitiva:** lo que cuesta a la persona recordar qué documento existe y cuándo pedirlo. No se elimina sin coste: la persona es el índice de lo que solo ella sabe que existe.

Un documento que se alcanza por un puntero escapa de la carga de contexto al precio de la línea del puntero; un documento sin puntero depende por completo de la carga cognitiva.

### Punteros de contexto

Un **puntero de contexto** es una referencia que nombra material fuera de contexto y la condición para ir a buscarlo. La `description` de una skill es un puntero; una línea de `AGENTS.md` que nombra un documento también.

- Un puntero declara **qué es** el material y **las ramas** que deben disparar su lectura. Una rama es un caso distinto que el documento resuelve; si dos sinónimos nombran la misma rama, se colapsan.
- El puntero se poda con más dureza que el cuerpo: cada palabra se paga en cada turno. Se pone delante la palabra que dispara y se quita la identidad que el cuerpo ya explica.
- Un material obligatorio detrás de un puntero débil es un defecto de varianza: primero se afila el puntero; solo si eso falla se mete el material en el cuerpo.

### Divulgación progresiva

La jerarquía de la información ordena el material por cercanía al uso:

1. **Paso en el archivo:** lo que el agente hace, en orden.
2. **Referencia en el archivo:** lo que se consulta a demanda; admite un conjunto plano de reglas.
3. **Referencia revelada:** un archivo separado al que apunta un puntero, cargado solo cuando ese puntero dispara.

La regla de la rama decide qué se revela: lo que necesitan todas las ramas se queda dentro; lo que solo alcanza algunas ramas va detrás de un puntero. La **co-localización** mantiene la definición, las reglas y las advertencias de un concepto bajo el mismo encabezado. La **proliferación** (sprawl) es el fallo contrario: un documento demasiado largo aunque cada línea sea útil; se corrige revelando referencia y dividiendo por rama o secuencia.

### Palabras guía y negación

Una **palabra guía** es un concepto compacto que el agente piensa al ejecutar el documento —`seam`, `bucle rojo`, `slice vertical`—. Repetida como token y no como frase, ancla un comportamiento con pocos tokens.

La **negación** es el fallo al lado: prohibir arrastra el comportamiento prohibido al contexto. Se escribe el comportamiento objetivo en positivo («escribe comentarios de una línea») y la prohibición se reserva para el límite duro que no se puede formular así, siempre acompañada del objetivo.

### Poda

- Cada significado tiene **una sola fuente de verdad**; duplicarlo cuesta mantenimiento y le da más prominencia de la que merece.
- El entorno —scripts, configuración, `--help`, estructura de carpetas— ya es fuente de verdad. Repetirlo en un documento es una caché que solo se justifica cuando la consulta es cara: la convención no escrita, el motivo de una elección, la trampa que ninguna configuración confiesa.
- Cada línea se revisa por relevancia. Un documento sin poda acumula **sedimento**: capas obsoletas que nadie se atreve a quitar.
- Un **no-op** es una instrucción que el modelo ya obedece por defecto. Se detecta ejecutando el documento, no debatiendo sobre el lector; si falla el test, se borra la frase entera, no se recorta.

### Criterios de finalización

Cada paso termina en un **criterio de finalización** que distingue hecho de no hecho. Dos propiedades lo hacen útil:

- **Claridad:** el agente puede decidir si ha terminado. Un límite vago («entendimiento alcanzado») invita a completar antes de tiempo; el remedio barato es afilar el límite, y solo si es irreducible se esconde el resto de la secuencia tras un contexto nuevo.
- **Exigencia:** el criterio pide trabajo real («cada modelo modificado explicado»), no una lista superficial. Los criterios más fuertes son comprobables y exhaustivos a la vez.

### Prudencia con el harness

Las mecánicas específicas de un harness —por ejemplo `disable-model-invocation` o metadatos propietarios de un agente— solo se adoptan después de verificar que la especificación aplicable y el harness que usamos las reconocen. Una idea de escritura es portable; un campo de frontmatter no.

# Flujo verificado para crear una skill en este repositorio

La guía anterior dice cómo debe ser una skill; esta sección fija en qué orden se construye y con qué comprobación se cierra cada pieza. Nació de una sesión real en la que se creó `animations-expert`: los errores captados allí (diagramas olvidados hasta que la persona los avisó y enrutadores desalineados del contrato) son los que este orden evita. Se sigue de principio a fin en cada skill nueva; una edición de una skill existente recorre el mismo camino piezas a las que toque.

## El orden y sus comprobaciones

1. **Contrato** —`src/<skill>/SKILL.md` con metadatos completos (`name` igual a la carpeta, `description` de disparo con límites, `metadata.version` SemVer) y menos de 500 líneas. Las reglas densas van a `references/` planas que se cargan justo a tiempo; los scripts deterministas, a `scripts/`. Prosa en castellano.
2. **Enrutador del repositorio** —`.skills/<skill>/SKILL.md`: metadatos idénticos al contrato (misma `description`) y una instrucción de leer `../../src/<skill>/SKILL.md`. El enrutador no copia reglas. *Comprobación: el frontmatter de contrato y enrutador difieren solo en nada.*
3. **Enrutador global, si existe** —`~/.config/opencode/skills/<skill>/SKILL.md` (estado local de la máquina, no versionado): mismo cuerpo que el del repositorio con las rutas en absoluto y la página de `docs/` citada. Si existe y no se actualiza, el agente seguirá descubriendo la versión anterior. *Comprobación: cuerpos equivalentes salvo rutas.*
4. **Página documental** —`docs/<skill>/index.html` replicando el cromado de una página existente (referencia recomendada: `docs/playwright-cli-usage/index.html`): `data-skill`, hoja común `../assets/site.css`, sin `<style>` inline, secciones completas (Qué hace, cuándo se activa, paquete, reglas, preguntas, diagramas, verificación) y **acento de la skill en `docs/assets/site.css` y en la tabla de acentos de `DESIGN.md`** —una página sin su acento definido se ve con el acento de otra.
5. **Diagramas archify, en la misma vuelta que la página** —especificaciones `docs/<skill>/flujo-de-trabajo.json` y `docs/<skill>/arquitectura.json` copiando la forma de una vecina, entregados con `node archify/archify/bin/archify.mjs deliver workflow|architecture <spec> --quality showcase` (requiere el checkout local de `archify/` con el parche de `docs/archify-local-patch.md`), con su sección «Los diagramas» en la página, enlaces en el footer y fila en la sección Documentación de `README.md`. *Comprobación: 9/9 checks en cada `deliver` y `*.delivery.json` junto a cada HTML; sin recibos, `check-repo` fallará y la página quedará coja.*
6. **Catálogo y registros** —tarjeta en `docs/index.html`, entrada completa en `README.md` (contrato y documentación), recuento de `PRODUCT.md` si declara cifras y entrada en `CHANGELOG.md` bajo su versión.
7. **Índice de disco** —si el entorno usa `.atl/skill-registry.md`, se refresca con `gentle-ai skill-registry refresh --cwd <proyecto>` (la skill `skill-registry` es su contrato); es un índice generado y no se edita a mano.
8. **Puerta completa** —toda la batería de la sección «Validación» del README, no solo `check-repo.py`. La página, el acento y los recuentos son lo que más se les escapa al gate del catálogo.
9. **Git** —rama corta, commit único Conventional Commits (descripción en inglés, `Refs: sk-N` en el cuerpo), integración `--no-ff` y contención verificada; push solo con confirmación expresa.

## Descripción en un único sitio

La `description` del frontmatter de una skill vive tres veces —contrato, enrutador del repositorio, enrutador global— pero se redacta una vez: cualquier edición de la descripción llega a los tres ficheros en el mismo cambio. Si entre el enrutador y el contrato hay diferencia de disparo, el agente descubre mal y la skill no se carga. La regla de Contributing obliga a revisar el enrutador en el mismo cambio, pero solo alguien que repase los tres ficheros detecta una divergencia de redacción sin cambio de sustancia: por eso el paso 2 y el paso 3 llevan su comprobación de diff.

# Guía de validación

Como los LLM van a usar tus skills, la mejor forma que he identificado de asegurar que son útiles es hacerlo en colaboración con LLM.

Es fundamental tener evaluaciones de tus skills para asegurar que los cambios que haces tienen un impacto positivo y no introducen regresiones. Un benchmark popular para skills es [SkillsBench](https://arxiv.org/abs/2602.12670), que puede servirte de inspiración.

Cuando tengas redactada la versión inicial de tus skills, puedes validar tu trabajo siguiendo estos pasos:

### Validación del descubrimiento

Los agentes cargan las skills basándose estrictamente en el frontmatter YAML. Prueba cómo interpreta un LLM tu descripción de forma aislada, para evitar falsos disparos (por ejemplo, que se active para una aplicación React cuando está pensada para Angular).

Pega exactamente el texto siguiente en un chat de LLM nuevo:

> Estoy creando una Agent Skill basada en la especificación de agentskills.io. Los agentes decidirán si cargan esta skill basándose enteramente en los metadatos YAML de abajo.
>
> ```
> name: angular-vite-migrator
> description: Migrates Angular CLI projects from Webpack to Vite and esbuild. Use when the user wants to update builder configurations, replace webpack plugins with rollup equivalents, or speed up Angular compilation.
> ```
>
> Basándote estrictamente en esta descripción:
> 1. Genera 3 prompts de usuario realistas que con total seguridad deberían disparar esta skill.
> 2. Genera 3 prompts de usuario que suenen parecido pero que NO deberían disparar esta skill (por ejemplo, migrar una aplicación React a Vite o simplemente actualizar versiones de Angular).
> 3. Critica la descripción: ¿es demasiado amplia? Propón una reescritura optimizada.

Además, encarga a los agentes tareas que esperas que disparen la lectura de una skill e inspecciona su proceso de razonamiento. Itera con el agente para identificar por qué eligió (o no) determinadas skills.

### Validación de la lógica

Asegúrate de que tus instrucciones paso a paso son deterministas y no fuerzan al agente a alucinar pasos que faltan.

Entrega al LLM tu `SKILL.md` completo y el árbol de directorios:

> Aquí tienes el borrador completo de mi SKILL.md y el árbol de directorios de sus archivos de apoyo.
> 
> ```
> ├── SKILL.md
> ├── scripts/esbuild-optimizer.mjs
> └── assets/vite.config.template.ts
> ```
> 
> [Pega aquí el contenido de tu SKILL.md]
> Actúa como un agente autónomo que acaba de disparar esta skill. Simula tu ejecución paso a paso ante la petición "Migra mi aplicación Angular v17 a Vite".
>
> Para cada paso, escribe tu monólogo interno:
> 1. ¿Qué estás haciendo exactamente?
> 2. ¿Qué archivo o script concreto estás leyendo o ejecutando?
> 3. Señala cualquier bloqueo de ejecución: indica la línea exacta en la que te ves obligado a adivinar o alucinar porque mis instrucciones son ambiguas (por ejemplo, cómo mapear los archivos de entorno de Angular a import.meta.env de Vite).

### Pruebas de casos límite

Fuerza al LLM a buscar vulnerabilidades, configuraciones no soportadas y estados de fallo propios de las herramientas web.

Pide al LLM que ataque tu lógica:

> Ahora cambia de rol. Actúa como un probador de QA implacable. Tu objetivo es romper esta skill.
> Hazme entre 3 y 5 preguntas muy específicas y exigentes sobre casos límite, estados de fallo o respaldos ausentes en el SKILL.md. Céntrate en:
>
> * ¿Qué ocurre si `scripts/esbuild-optimizer.mjs` falla por una dependencia CommonJS heredada?
> * ¿Qué ocurre si el `angular.json` del usuario contiene builders de Webpack muy personalizados (`@angular-builders/custom-webpack`) que Vite no soporta?
> * ¿Hay suposiciones implícitas sobre el entorno Node del usuario que yo haya asumido?
>
> No corrijas estos problemas todavía. Hazme solo las preguntas numeradas y espera a que las responda.

### Refinamiento de la arquitectura

A menudo los LLM intentan meter archivos de configuración grandes directamente en el prompt principal. Usa este paso para imponer la divulgación progresiva y reducir el consumo de tokens.

Pide al LLM que aplique tus correcciones y reestructure la skill:

> A partir de mis respuestas a tus preguntas sobre casos límite, reescribe el archivo SKILL.md aplicando estrictamente el patrón de diseño de divulgación progresiva:
>
> 1. Mantén el `SKILL.md` principal estrictamente como un conjunto de pasos de alto nivel, con comandos en imperativo y tercera persona (por ejemplo, Ejecuta el script de esbuild, Lee la plantilla de configuración de Vite).
> 2. Si hay reglas densas, plantillas grandes de `vite.config.ts` o esquemas complejos de `angular.json` que ahora mismo están en el archivo, elimínalos. Indícame que cree un archivo nuevo en `references/` o `assets/`, y sustituye el texto de `SKILL.md` por una orden estricta de leer ese archivo concreto solo cuando sea necesario.
> 3. Añade al final una sección dedicada a la gestión de errores que incorpore mis respuestas sobre los respaldos de Webpack y la resolución de CommonJS.
