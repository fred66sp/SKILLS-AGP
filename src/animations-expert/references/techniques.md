# Recetas de técnicas

Recetas operativas de los patrones del contrato, cada una con su alternativa bajo `prefers-reduced-motion` incorporada. Se leen durante la Fase C, una receta por patrón; no se improvisa una receta estando aquí.

## 1. Split & stagger: texto carácter a carácter o palabra a palabra

Cuándo: héroes, titulares, líneas que entran con la carga o al entrar en viewport.

1. Divide en el navegador con JS mínimo: envuelve cada unidad (carácter, palabra o línea; palabra por defecto, carácter solo si el efecto lo exige) en un `span` con `display: inline-block`. El acceso léxico se proyecta: el contenedor lleva el texto plano en su `aria-label` (o `aria-label` calculado con el contenido original) y `aria-hidden="true"` en los `span`.
2. Los estados: el contenedor lleva `overflow: hidden` solo cuando el movimiento lo cruza; las unidades parten de `transform: translateY(<desplazamiento>)` con `opacity: 0` y suben a cero. La distancia de partida es 0.6–1.2em para palabras, 1–2em para líneas con clip.
3. Ejecuta la secuencia con WAAPI o animaciones CSS con retardo por variable:

```css
.split > span { animation: rise .5s cubic-bezier(.22,1,.36,1) both; animation-delay: calc(var(--i) * 35ms); }
@keyframes rise { from { transform: translateY(110%); opacity: 0; } }
```

```js
const items = el.querySelectorAll('span');
items.forEach((s, i) => s.style.setProperty('--i', i));
```

4. Variantes de llegada (las del stagger de texto): **rise** (sube desde el clip), **cascade** (cae desde arriba con solape mayor), **flip** (rotateX pequeño en la unidad, con `perspective` en el contenedor y solo en titulares), **spring** (curva `back` con recorrido corto; nunca sobre texto largo), **scatter** (semilla fija; x e y aleatorios pequeños con desfase aleatorio sobre el paso base).
5. Reduced motion: los `span` no se transforman: el contenedor entra con un único fundido `opacity` de 200 ms, o nada si ya está en viewport al cargar.
6. Interacción posterior (hover por unidad, onda del cursor): los `span` conservan la clase; se anima transform/opacity solo, y el texto no cambia de línea: mídelo en el ancho móvil mínimo.

## 2. FLIP: animar un cambio de layout como transformación

Cuándo: reordenar, expandir de rejilla a detalle, mover algo en el DOM sin que salte.

1. **First**: mide `getBoundingClientRect()` de los elementos que van a moverse.
2. Ejecuta el cambio de layout real (DOM, clase, orden).
3. **Last**: vuelve a medir.
4. **Invert**: aplica `transform: translate(dx, dy) scale(sx, sy)` con origen superior izquierda, la diferencia invertida.
5. **Play**: anima a la identidad (`transform: none`) con WAAPI, 300–450 ms y curva `ease-out`. Terminada la animación, `onfinish` limpia el estilo inline.

```js
function flip(nodos, cambio){
  const antes = new Map([...nodos].map(n => [n, n.getBoundingClientRect()]));
  cambio();
  [...nodos].forEach(n => {
    const a = antes.get(n), b = n.getBoundingClientRect();
    const dx = a.left - b.left, dy = a.top - b.top, s = a.width / b.width;
    if (!dx && !dy && s === 1) return;
    n.animate([
      { transform: `translate(${dx}px, ${dy}px) scale(${s})` },
      { transform: 'none' }
    ], { duration: 350, easing: 'cubic-bezier(.22,1,.36,1)' });
  });
}
```

6. El texto distorsionado por `scale` se salva de dos maneras: contador de escala en el hijo (escala el contenedor y desescala el contenido con transform inversión) o, si el contenido es rico, anima solo posición y usa fundido para el tamaño. La distorsión de texto visible por encima de 300 ms no se acepta.
7. Al abrir un detalle desde una celda, el foco se mueve al detalle al terminar la animación; al cerrar, vuelve al origen de la celda. `dialog` con `showModal()` es el envase natural; si no hay dialog, `tabindex="-1"` + `focus({ preventScroll: true })`.
8. Reduced motion: sin FLIP — el cambio de layout ocurre y el contenido nuevo entra con un fundido de 150 ms. Nada viaja.

## 3. Mostrar por scroll: reveal y scroll-driven

Cuándo: contenido revelado al entrar en el viewport o ligado al progreso del scroll.

1. Entradas binarias (aparece una vez): `IntersectionObserver` con `threshold` 0.15–0.3 y `rootMargin` generoso; al disparar, añade la clase que anima y `unobserve` (one-shot). Con stagger entre hermanos: retardo por índice dentro del disparo, no por viewport.
2. Progreso continuo (parallax, pinned, zoom por scroll): scroll-driven CSS cuando el navegador lo soporta:

```css
@supports (animation-timeline: view()) {
  .reveal { animation: rise 1s linear both; animation-timeline: view(); animation-range: entry 0% entry 80%; }
}
```

3. Respaldo sin scroll-driven: `IntersectionObserver` para imágenes secuenciales y, para el progreso real, un `requestAnimationFrame` que lee `scrollY` solo mientras hay elementos activos en viewport (pausar el bucle fuera de vista).
4. Nada secuestra el scroll: ni scroll hijacking, ni captura de la rueda para dramatizar. Si algo exige scroll sincronizado, declara el coste y pide permiso.
5. Distancia de lectura: el contenido revelado nunca avanza más rápido del ritmo de lectura; si el efecto depende de velocidad, responde a la posición, no al raspado.
6. Reduced motion: el contenido está visible ya al cargar (sin disparo por viewport), y el progreso ligado al scroll se sustituye por estados estáticos.

## 4. Rejilla a detalle (y rejilla 3D secuencial)

Cuándo: un mosaico de imágenes que se convierte en vista de detalle, o una rejilla que se pliega en 3D.

1. La versión plana es el patrón de elemento compartido (ver [composition](composition.md), «Transición de escena»): la celda pulsada se expande con FLIP o transform calculado; las demás ceden; el detalle aparece en el destino del actor.
2. La versión 3D secuencial (la ola de tiles): el contenedor lleva `perspective` (800–1200px) y cada tile recibe un retardo por distancia al eje del giro: `delay = dist * paso`. El giro es `rotateX/rotateY` de 60–90° con `transform-origin` en el filo compartido, y la ola recorre el conjunto en la dirección de la narración (izquierda→derecha o desde el centro).
3. La ruta del detalle: los tiles salen secuenciales, el detalle entra cuando el último tile lleva el 70 % de su recorrido; el texto del detalle sube con stagger de líneas.
4. Nunca se anima la geometría del grid: el efecto vive en transform de cada tile dentro de una cuadrícula estática.
5. Touch: el efecto requiere gesto de tap limpio; los tiles no son objetivo de arrastre salvo encargo explícito.
6. Reduced motion: sin ola ni giro — la rejilla se atenúa una vez (150 ms) y el detalle se muestra directamente.

## 5. Poses de espera: transiciones de item reversibles

Cuándo: un item que se dispone a irse (hover sostenido, selección, gesto de arrastre) y puede volver o consumarse.

1. La pose es un estado, no una animación: una clase (`.is-lifted`, `.is-waiting`) con la transformación de espera aplicada por CSS. Llegar a la pose es una transición; quedarse en ella no consume.
2. El repertorio de poses es una familia: esquina (se encoge hacia una esquina), caída hacia delante (rotateX con origen inferior), pulso (scale oscilante reservado a items estáticos), portada (rotateY hacia el filo), tránsito (se desliza y sale por un borde). Elige una por producto: las poses son el gesto recurrente de la identidad de movimiento.
3. El z-index sube al levantar y baja al asentar; sin z-index, la pose se corta con los hermanos. El z-index se anima en la primera mitad con `transition` de `transform` y `box-shadow` (no de z-index), y las sombras acompañan la elevación.
4. El retorno a reposo es automático al soltar: la misma transición con duración de salida (más corta). Nada queda a medio levantar tras un clic o un cambio de página.
5. Reduced motion: la pose de espera queda en un levantamiento mínimo (sombra sin desplazamiento) o en realce de borde; lo esencial es que el estado seleccionado se distinga sin transformación.
