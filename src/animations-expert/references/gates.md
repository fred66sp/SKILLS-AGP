# Puertas de accesibilidad, rendimiento y evidencia

La verificación del movimiento, igual que la calidad visual, no se afirma: se observa. Esta referencia se aplica en la Fase D y define la evidencia con que se cierra en la Fase E.

## Puerta de accesibilidad

| # | Comprobación | Método | Resultado esperado |
|---|---|---|---|
| A1 | `prefers-reduced-motion` respetada en todo elemento animado | Emular reduce en el navegador (o SO) y recorrer la página | Ningún desplazamiento, giro ni escala; solo fundidos ≤ 200 ms o nada; contenido completo accesible |
| A2 | Nada esencial solo por movimiento | Revisar advertencias, estados y resultados sin mirar la animación (o con reduce) | Toda información llega también por texto, estado o `aria` |
| A3 | El foco no se pierde durante la transición | Recorrer con teclado cada disparo: tab, enter, escape | El foco visible permanece en el consumidor o salta al destino terminada la animación; nunca a `body` ni a un elemento oculto |
| A4 | Contenido disponible sin JS y sin animar | Deshabilitar JS y cargar | El contenido y las acciones funcionan; operar sobre estado en CSS puro se declara si no es posible |
| A5 | Sin bucles que bloqueen la lectura | Observar los ambientales 10 s | Pausados o detenidos al salir del viewport; la intensidad no compite con el texto |
| A6 | Sin riesgo de crisis | Revisar efectos con destello | Menos de 3 destellos por segundo (WCAG 2.3.1); nada rojo brillante alternando |

Patrón de reduce aplicado (por orden de preferencia):

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
  }
}
```

La regla global basta como red de seguridad, pero las recetas exigen su alternativa explícita (fundido corto); si una coreografía deja contenido ilegible u oculto bajo esa regla global, la receta está mal: se corrige en la receta, no con más CSS encima.

## Puerta de rendimiento

| # | Comprobación | Método | Resultado esperado |
|---|---|---|---|
| P1 | Solo transform y opacity en la línea de tiempo | Repasar las animaciones del propio cambio | Nada de width, height, top, left, margin, font-size animados sin justificación escrita |
| P2 | Sin jank por layout durante el gesto | Reproducir la interacción y observar (throttling si se dispone) | Sin saltos ni recalculos visibles; el gesto no dispara scrolling pegado |
| P3 | `will-change` con presupuesto | grep de `will-change` | Solo elementos en riesgo medido; se retira terminada la animación (o vive solo en el estado que la dispara) |
| P4 | Animaciones fuera de viewport no gastan | Repasar los ambientales y scroll-driven | Pausadas al salir (`animation-play-state`, `unobserve`, o `content-visibility` según el caso) |
| P5 | Imágenes y capas que viajan | Revisar los actores principales | Decodificadas antes (`img.decode()` o precarga) si participan en la transición; sin escalados del navegador evitables |

## Evidencia de render (lo que cierra)

1. **Qué se entrega**: la secuencia completa observada en render — no el código ni la intención. Con navegador disponible, conforme a `playwright-cli-usage`: su puerta de confirmación manda —briefing y sí explícito antes de abrir— y sin ella la evidencia de render se declara pendiente; después, abrir, esperar estado estable y recorrer los disparos.
2. **Matriz mínima**: cada coreografía observada con (a) reduce desactivado, (b) reduce activado, en (c) móvil 390px y (d) escritorio 1440px. Un estado que no aparece en la matriz se declara pendiente; no se da por verificado.
3. **Lo que se declara siempre**: duración observada de las transiciones de escena, si el foco quedó donde se prometió, y qué comprobación quedó pendiente por falta de herramienta.
4. **Capturas**: una captura congela un instante; para transición sirve como referencia del estado final o de un frame de la pose, no como evidencia de la trayectoria. La trayectoria se declara observada en vivo o es pendiente.
5. **Corrección**: cada defecto (curva que molesta, foco perdido, jank, destello) corrige en la causa raíz (receta, stylesheet o trigger) y vuelve a la matriz; una corrección no se cierra con la matriz anterior.

## Declaración de cierre (plantilla)

```text
Coreografía: <listado de movimientos con motor, curva y orden>
Métricas: <duraciones medidas; presupuesto P1–P5: resultado>
Evidencia: matriz A/B (reduce on/off) × móvil/escritorio observada en <entorno>;
  pendiente: <lo que no se pudo observar y con qué herramienta se sustituiría>
Accesibilidad: A1–A6 <resultado>; defectos conocidos: <ninguno / lista con dueño>
```
