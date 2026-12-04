---
name: animations-expert
description: "Diseña, compone y verifica animación y transiciones web —de páginas, textos y elementos— con coreografía explícita: qué mueve cada capa, en qué orden y por qué. Úsalo al animar entradas y salidas, transición a vista de detalle, texto dividido con stagger, microinteracciones y hover, animaciones dirigidas por scroll o efectos sobre rejillas y mosaicos, o al revisar curvas, ritmo y rendimiento del movimiento. Exige intención antes de keyframes, técnica más barata antes de librería y accesibilidad declarada (prefers-reduced-motion, teclado y foco) antes de cerrar. No se usa para calidad visual estática de composición, color o tipografía (web-interface-visual-design), ni para las identidades, tokens y gobernanza del sistema de diseño (design-system-architect), ni para backend o pruebas funcionales."
metadata:
  version: "1.1.1"
---

# Animación y composición de movimientos web

Produce movimiento con intención, no decoración. Toda animación declara su propósito en una frase antes de escribirse; la coreografía —orden, ritmo y curvas— se decide antes que el código. La fuente de verdad del resultado es el render: un timeline en la cabeza no demuestra que el movimiento se lee bien.

## Responsabilidad y límites

- Posee las decisiones de movimiento: intención, composición/coreografía, curvas y temporización, técnicas de animación y transición, el presupuesto de rendimiento que imponen y la accesibilidad del movimiento.
- Consume, no impone: si el proyecto define tokens de duración o de aceleración en su sistema de diseño (`design-system-architect`), se usan tal cual; si no, declara un conjunto mínimo y lo propone como decisión del proyecto (un ADR suyo, no aquí). La calidad estática y la composición son de `web-interface-visual-design`; el movimiento añade, no repara. El estilo del JavaScript con que se programa es de `javascript-idiomatic-style`; la inspección renderizada con navegador, de `playwright-cli-usage` cuando esté disponible.
- Trabaja sobre el stack presente: CSS, DOM y WAAPI primero. No introduce una librería de animación nueva sin permiso explícito; GSAP solo entra si el proyecto ya lo trae (véase la tabla de decisión).
- No inventa datos, métricas de rendimiento ni decisiones de producto. Distingue lo observado, lo propuesto y lo presumido.

## Coordinación con las skills vecinas

- Se activa por su encargo aunque no haya sistema ni revisión visual en curso; no exige que `design-system-architect` ni `web-interface-visual-design` participen.
- Traspasa a `design-system-architect` la falta de un token de duración o aceleración y cualquier decisión protegida que el movimiento toque: propone el valor, no lo adopta por su cuenta. Traspasa a `web-interface-visual-design` los problemas de composición, jerarquía o color: el movimiento añade, no repara una base débil.
- Los traspasos pueden volver en cualquier orden: una animación puede descubrir un hueco de sistema o de composición y devolverlo sin cerrar el encargo. No es una cascada rígida ni un requisito de tres pasos.
- Si interviene más de una skill, el cierre es conjunto: render observado, responsive, teclado y foco, y movimiento con `prefers-reduced-motion` activo e inactivo, cada uno con la evidencia de su dueño. Este contrato aporta el movimiento; no repite los métodos de los otros.

## Procedimiento operativo

### 1. Fase A: Fijar la intención

1. Enumera cada movimiento propuesto con su motor y su propósito en una frase: qué pasa, qué lo dispara y qué beneficia al lector. Un movimiento sin propósito se descarta antes de diseñarlo.
2. Define el estado inicial y el final de cada elemento animado, incluidos los que no se mueven pero cambian de contenido, reciben el foco o forman parte de la escena (capas apiladas, z-index, recortes). Un elemento con foco que desaparece más pronto de lo que el usuario teclea pierde el foco.
3. Decide con antelación cómo se mide el éxito: qué debe suceder a 390, 768 y 1440 CSS px, con `prefers-reduced-motion` activada y desactivada, y qué comprobación renderizada lo demostraría.
4. Pregunta solo si hay decisión de producto (marca, carga, contenido); lo reversible se declara como supuesto mínimo y se procede.

### 2. Fase B: Definir la coreografía

1. Sobre el inventario de A, ordena el movimiento: qué entra primero, qué responde tras qué, qué se queda quieto. Una sola protagonista en cada instante; los efectos secundarios entran después y más cerca. Lee [composition](references/composition.md) para el vocabulario y los patrones de composición (capas, stagger, contrapeso, cierre) antes de fijar tiempos.
2. Elige el motor por efecto, no por costumbre: disparadores de puntero prefieren CSS; entradas coreografiadas, WAAPI; seguimiento de scroll, scroll-driven o `IntersectionObserver`; cambio de relación de layout, FLIP; timeline compleja, GSAP solo si el proyecto ya lo trae. La tabla de decisión del final la fija este paso.
3. Fija el ritmo con curvas canónicas y duraciones de escala: micro 100–200 ms, ligero 200–450 ms, entrada 300–500 ms, salida más corta que su entrada (regla 0,5–0,7×). No introduzcas un tiempo arbitrario sin justificarlo con el ritmo del conjunto.

### 3. Fase C: Implementar el mínimo que funciona

1. Implementa por estrategia de menor coste: `transform` y `opacity` viven en el compositor; las animaciones sobre geometría (ancho, alto, `top`, `left`) se justifican o se substituyen por transform. `will-change` solo en elementos en riesgo y se retira cuando la animación termina.
2. Para cada patrón concreto, consulta la receta antes de improvisar: [techniques](references/techniques.md) incluye FLIP, split & stagger de texto, mostrar por scroll, transición de rejilla a detalle y rejilla 3D, cada receta con su alternativa bajo `prefers-reduced-motion` ya incorporada.
3. Conserva la accesibilidad dentro de la implementación: atributos `aria` correctos, contenido real disponible sin JavaScript, el foco nunca animado fuera de la vista mientras el usuario teclea, y nada esencial transmitido solo por movimiento.

### 4. Fase D: Puerta de accesibilidad y rendimiento

1. Aplica la puerta de [gates](references/gates.md): presupuesto de estilo (propiedades que pasan al compositor), verificación `prefers-reduced-motion`, navegación por teclado, foco y narrador, con la evidencia recogida.
2. Con reduce activo, la página sigue legible y operable: las coreografías se reducen a fundidos u opacidades y nada indispensable desaparece. Las alternativas están en la receta, no improvisadas al llegar aquí.

### 5. Fase E: Verificar el render

1. Inspecciona el movimiento renderizado, no el código: la única evidencia válida es la transición completa observada, con reduce activo y desactivado, en móvil y escritorio. Si hay herramientas de navegador, úsalas conforme a `playwright-cli-usage`; sin herramienta, declara validación visual pendiente en lugar de afirmarla.
2. Comprueba lo prometido en la Fase A: ritmo, jerarquía de movimiento y ausencia de sobresaltos o destellos (tres destellos o más por segundo no se aceptan).
3. Corrige en la causa raíz y vuelve a renderizar; una captura antigua no es evidencia del código corregido.

### 6. Fase F: Cerrar con límites explícitos

1. Declara la coreografía final: capas, orden, motor y curva por movimiento, y qué tokens del sistema se consumieron.
2. Separa lo comprobado (render con evidencia, reduce activo/inactivo, responsive) de lo presumido, y enumera defectos y validaciones pendientes.

## Tabla de decisión de motor

| Necesidad | Opción | Motivo |
|---|---|---|
| Estado en hover, foco, expandir, plegar, conmutar sin estados de JS | CSS `transition` | Más barato y declarativo; vive en el CSS del componente |
| Entrada coreografiada, stagger, intercambio, timeline sencilla | WAAPI (`element.animate`) | El tiempo vive en JS sin cargar una animación CSS por elemento |
| Animar por posición o velocidad de scroll | scroll-driven (CSS `animation-timeline`) con `IntersectionObserver` como respaldo | Sin bucle de `requestAnimationFrame` ni librería |
| Cambio de relación de layout (reordenar, de rejilla a detalle) | FLIP: medir antes y después, animar la transformación | De este modo no se anima la geometría sino la transformación |
| Timeline compleja, sincronía por grupos, scripting de secuencia | GSAP, solo si el proyecto ya lo trae | Nunca se introduce una dependencia nueva por animar |

## Gestión de errores y criterio de cierre

- Si el sistema de diseño del proyecto no define movimiento, declara el conjunto propuesto (duraciones y curvas) y propónlo como tal; no lo presenta como una decisión de marca ya adoptada.
- Si la técnica pedida no se sostiene en el stack (sin WAAPI, navegador sin scroll-driven), declara el hueco, ofrece la alternativa con su coste y no la camufla con código frágil.
- Si el render no puede inspeccionarse con las herramientas disponibles, cierra con «validación visual pendiente» y nunca como «verificado» lo solo leído en el código.
- Una coreografía que el render contradice impide el cierre: falta lo que la Fase E exige tras corregir.
