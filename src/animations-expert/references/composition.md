# Composición y coreografía del movimiento

Vocabulario y patrones para decidir el orden, el ritmo y el reparto de papeles antes de escribir código. Se lee durante la Fase B del contrato, no a posteriori.

## Los tres filtros de la intención

Cada movimiento propuesto responde a tres preguntas; sin las tres, se descarta:

1. **Propósito**: ¿qué comunica o resuelve? (orientar: de dónde vino este elemento; jerarquizar: qué es lo importante ahora; feedback: la acción se registró; continuidad: este panel y aquel detalle son el mismo sitio).
2. **Disparador**: ¿qué lo mueve? (carga, entrada en viewport, puntero, foco, teclado, cambio de estado, scroll, tiempo).
3. **Beneficio**: ¿qué gana el lector? Si la respuesta es «se ve más moderno», no es un beneficio: es decoración y sobrecarga sensorial.

## Reparto de papeles: una protagonista por instante

El ojo sigue una sola trayectoria a la vez. En cada instante de la coreografía hay un elemento protagonista y el resto es acompañamiento:

- **Protagonista**: el elemento sobre el que debe caer la atención. Se mueve primero, más lejos o más rápido; su curva es la más expresiva del conjunto.
- **Secundarios**: entran a continuación (10–90 ms después) y con desplazamiento menor. Comparten familia de curvas con el protagonista pero amortiguada.
- **Ambiente**: lo que se mueve sin disparador ni protagonista (marquesinas, partículas, brillos). Debe ser pausable, sutil y el primero en caer bajo `prefers-reduced-motion`. Nunca compite con contenido que se lee.

## El stagger: despliegues secuenciales

Un stagger distribuye el mismo movimiento en una serie con retardo por índice. Decide siempre dos cosas: el orden y el solape.

- **Retardo por índice**: `delay = index * paso`, con paso de 20–60 ms por elemento para series cortas (≤10) y 5–20 ms para series largas; el conjunto nunca supera ~600 ms desde el primero al último.
- **Órdenes con intención**: lineal (lectura), centro hacia fuera (énfasis simétrico), por distancia (rejillas grandes: la ola parte del centro o del clic), aleatorio con semilla (textura, no caos: fija la semilla para que el replay sea idéntico).
- **Solape**: cada elemento empieza cuando el anterior lleva recorrida el 60–80 % de su duración. Con solape 100 % es una secuencia; por debajo de 30 % es un muro que cae entero. El solape es lo que convierte una lista en una ola.
- **La curva manda**: en un stagger, la curva de entrada importa más que la duración. `ease-out` o `cubic-bezier(0.22, 1, 0.36, 1)` («anticipación corta») para llegadas; curvas de rebote (`back.out`, `elastic`) solo si la identidad del proyecto lo justifica y nunca en elementos que llevan texto.

## Contrapeso: entrar y salir no son simétricos

- La salida siempre es más corta que su entrada (0,5–0,7×): lo que se va ya se vio, no hay que despedirlo.
- La entrada anticipa el destino (el elemento llega ligeramente pasado o pasado el punto y se asienta); la salida no anticipa, simplemente cede.
- Al conmutar de estado A a B, lo nuevo entra con la misma curva que lo viejo salió, invertida y más rápida: la escena parece respondida, no sustituida.

## Cierre: la coreografía termina en un estado

Cada transición acaba en un estado estable, no de vuelta al vacío. Al dibujar la secuencia, el último frame es el estado de reposo del siguiente gesto: si un panel se abre con una capa que se retira, esa capa no desaparece — se convierte en el borde o sombra del panel abierto. El cierre es lo que distingue una coreografía de una cadena de efectos.

## Transición de escena con elemento compartido

El patrón de las transiciones de item (rejilla a detalle, carta que se expande, ficha que vuela):

1. El elemento pulsado sube su z-index y se convierte en el actor único: todo el movimiento de la escena lo ejecuta él.
2. Sus hermanos ceden: se atenúan (opacity), retroceden levemente (scale 0.96–0.98) o se apartan; se mueven durante la primera mitad y se quedan quietos.
3. El actor viaja a su pose destino (posición y escala del detalle, o una pose de espera: girado, escondido tras el borde, desvanecido con estiramiento) mientras la página indica el cambio (superficie que se atenúa, fondo que se enfoca).
4. El detalle real aparece terminando la trayectoria del actor; el foco y el scroll se transfieren allí, nunca antes.
5. El retorno es el espejo: mismas curvas al revés, misma duración o menor.

Coste total objetivo de una transición de escena accionada: 350–700 ms. Por encima de ~800 ms sin petición explícita, la espera se siente como bloqueo.

## Presupuesto de coreografía

Una página animada no suma coreografías: las limita.

- Una identidad de movimiento por producto: dos o tres curvas, un rango de duraciones y un gesto recurrente (la ola, el pliegue, la caída). Reutilizarlos es lo que se lee como estilo.
- Contados con los ambientales: si una pantalla necesita más de 4 tipos de movimiento simultáneos, hay uno de más.
- Todo movimiento decorativo tiene interruptor: `prefers-reduced-motion` y, en loops, pausa al salir del viewport.
