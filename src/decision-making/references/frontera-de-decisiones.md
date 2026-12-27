# Frontera de decisiones

Cómo resolver la información que solo tiene la persona antes de evaluar alternativas. Se usa en el Paso 2 (Definir) cuando el encargo está difuso o depende de varias decisiones abiertas. Está adaptado de la disciplina `grilling` de [mattpocock/skills](https://github.com/mattpocock/skills) (MIT), con la regla de este repositorio de una pregunta por turno.

## Árbol y frontera

Las decisiones de un encargo forman un árbol: unas dependen de otras. La **frontera** son las decisiones cuyos prerrequisitos ya están resueltos y que por tanto se pueden preguntar ahora sin adivinar respuestas todavía no escuchadas.

- Mantén la lista de decisiones pendientes y sus dependencias.
- Pregunta solo lo que está en la frontera; una decisión que depende de otra todavía abierta espera.
- Tras cada respuesta, recalcula la frontera: lo resuelto desbloquea preguntas que antes no se podían formular.

## Hechos y decisiones

Los **hechos** los investiga el agente: archivos, código, herramientas, documentación, configuración. No se le pregunta a la persona lo que se puede comprobar con una herramienta.

Las **decisiones** son de la persona: objetivo, tolerancia al riesgo, restricciones desconocidas, autorización para lo irreversible o elección entre alternativas válidas. Cada una se le presenta y se espera su respuesta.

## Una pregunta por turno

Este repositorio formula como máximo una pregunta a la vez. No se agrupan rondas de varias preguntas.

1. Elige de la frontera la decisión que más cambia la recomendación o la que desbloquea más decisiones posteriores.
2. Formula una sola pregunta, concreta y en términos de la decisión, no del procedimiento.
3. Acompáñala de tu **respuesta recomendada** y de una razón breve. Redáctala de modo que un «sí» acepte la recomendación; si la persona quiere otra cosa, lo dirá.
4. Detente y espera. No continúes con supuestos mientras la respuesta no llega.
5. Registra la decisión resuelta y vuelve a calcular la frontera.

## Condición de parada

El proceso termina cuando la frontera está vacía: no queda ninguna decisión abierta en la frontera y los hechos relevantes están comprobados. Entonces se pasa a evaluar alternativas o a recomendar; no se actúa antes salvo que la persona lo pida.

Si una decisión no puede resolverse con la información disponible, se declara como desconocida con la pregunta exacta que la desbloquearía; no se rellena con una suposición presentada como hecho.

## Cuándo no usarla

- En D0 no se pregunta: se responde en una o dos frases.
- Si la persona pide una recomendación inmediata con los datos disponibles, no se interroga: se declaran los supuestos y la recomendación con lo que la cambiaría.
- Si el único hueco es un hecho comprobable, se comprueba y no se pregunta.
