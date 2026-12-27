# Cuerpo de una pull request

Guía para redactar el cuerpo de una pull request cuando el repositorio ya tiene mecanismo de PR o revisión. No crea un mecanismo donde no existe. Adaptada de la skill `pr` de [mattpocock/skills](https://github.com/mattpocock/skills) (MIT).

Usa la terminología del dominio del proyecto, omite preámbulos y escribe lo justo para que quien revisa entienda qué cambia y qué riesgo asume. Redacta secretos y datos personales antes de pegar cualquier salida.

## Plantilla

```markdown
## Resumen

<la vista más pequeña que haga entender el cambio>

## Evidencia

- **Antes:** <salida, prueba fallida, captura o medición>
  **Después:** <salida, prueba superada, captura o medición>

## Peligro del merge

**Puerta:** <una dirección o dos direcciones>

<descripción opcional>

**Blast radius:** <alcance del impacto>

<ramificaciones potenciales, si las hay>
```

## Secciones

### Resumen

Elige la vista más pequeña que haga claro el punto principal. Según el caso:

- **Pseudocódigo** para lógica o algoritmos.
- **Árbol de llamadas** para flujo de control.
- **Árbol de componentes** para interfaz, con el estado y los límites que importan.
- **Árbol de archivos** para responsabilidades o un refactor amplio.
- **Mermaid** para interacción, control o flujo de datos.
- **Diff** cuando el asunto es qué cambia y la forma ya existe.

Acompaña cada visual con el texto breve que lo sitúa y deja solo lo que responde a la pregunta del cambio. Si el cambio es simple, un párrafo puede bastar.

### Evidencia

Muestra que el cambio funciona con evidencia concreta, antes y después:

- Capturas si el entorno está preparado y el cambio es visual.
- Resultados de ejecución: la prueba exacta que fallaba y ahora pasa, la salida de consola, la medición antes y después.

La salida de un subagente no es evidencia por sí sola: cita lo que se ejecutó y se observó.

### Peligro del merge

Declara el coste de equivocarse:

- **Puerta de una dirección:** deshacerla exige reescribir datos, historia o contratos; trátala con más verificación.
- **Puerta de dos direcciones:** revertirla es barato; el riesgo es menor.
- **Blast radius:** alcance del impacto si el cambio falla: consumidores, datos, interfaz, despliegue, rendimiento.

No es una sección ritual: si no hay peligro relevante, dilo en una línea en lugar de inventar riesgos.
