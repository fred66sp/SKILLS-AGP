# Baseline de smells de código

Doce smells de código de *Refactoring* (Martin Fowler, capítulo 3) que se aplican como heurística aunque el repositorio no documente estándares. Cada uno dice **qué es** y **cómo arreglarlo**, para que el hallazgo llegue con su arreglo.

Reglas que lo atan:

- **El repositorio manda.** Un estándar documentado del repositorio siempre sobrescribe: donde el estándar avala algo que el baseline marcaría, se suprime el smell.
- **Siempre es juicio.** Se etiqueta como posible («posible Feature Envy»), nunca como violación dura.
- **Se omite lo que el tooling ya fuerza** (linter, formateador, compilador, tipos, analizador estático).
- **Reporta con cita:** nombre del smell y hunk o líneas citadas del diff.

## Mysterious Name (nombre misterioso)

- **Qué es:** una función, variable o tipo cuyo nombre no revela qué hace o qué guarda.
- **Cómo arreglarlo:** renómbralo; si no encuentras un nombre honesto, el diseño está turbio y hay que aclararlo antes de renombrar.

## Duplicated Code (código duplicado)

- **Qué es:** la misma forma lógica aparece en más de un hunk o fichero del cambio.
- **Cómo arreglarlo:** extrae la forma compartida y llámala desde los dos sitios.

## Feature Envy (envidia de funcionalidad)

- **Qué es:** un método que accede a los datos de otro objeto más que a los suyos propios.
- **Cómo arreglarlo:** mueve el método al objeto cuyos datos envidia.

## Data Clumps (grupos de datos)

- **Qué es:** los mismos pocos campos o parámetros viajan siempre juntos, como un tipo que pide nacer.
- **Cómo arreglarlo:** agrupa esos campos en un tipo único y pásalo en lugar de la lista.

## Primitive Obsession (obsesión por primitivos)

- **Qué es:** un primitivo o una cadena que representa un concepto de dominio que merece su propio tipo.
- **Cómo arreglarlo:** da al concepto un tipo pequeño propio.

## Repeated Switches (condicionales repetidos)

- **Qué es:** el mismo `switch` o cascada de `if` sobre el mismo tipo se repite en el cambio.
- **Cómo arreglarlo:** sustitúyelo por polimorfismo, o por un único mapa que compartan todos los sitios.

## Shotgun Surgery (cirugía por escopeta)

- **Qué es:** un cambio lógico obliga a ediciones dispersas por muchos ficheros del diff.
- **Cómo arreglarlo:** reúne en un solo módulo lo que cambia junto.

## Divergent Change (cambio divergente)

- **Qué es:** un fichero o módulo se edita por varias razones no relacionadas.
- **Cómo arreglarlo:** parte el módulo para que cada uno cambie por una sola razón.

## Speculative Generality (generalidad especulativa)

- **Qué es:** abstracciones, parámetros o ganchos añadidos para necesidades que la spec no tiene.
- **Cómo arreglarlo:** bórralos; vuelve a inline hasta que aparezca una necesidad real.

## Message Chains (cadenas de mensajes)

- **Qué es:** una navegación larga `a.b().c().d()` que el llamador no debería conocer.
- **Cómo arreglarlo:** esconde el recorrido detrás de un solo método en el primer objeto.

## Middle Man (intermediario)

- **Qué es:** una clase o función que casi solo delega en otra.
- **Cómo arreglarlo:** elimínala y llama directamente al destino real.

## Refused Bequest (herencia rechazada)

- **Qué es:** una subclase o implementador que ignora o sobrescribe la mayor parte de lo que hereda.
- **Cómo arreglarlo:** quita la herencia y usa composición.
