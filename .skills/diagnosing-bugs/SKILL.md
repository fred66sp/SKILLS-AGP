---
name: diagnosing-bugs
description: "Diagnostica defectos difíciles y regresiones de rendimiento con un bucle rojo/verde: primero construye y ajusta una señal reproducible que falle con el síntoma exacto; luego reproduce, minimiza, ordena 3–5 hipótesis falsables, instrumenta cambiando una variable cada vez y corrige con una prueba de regresión en un seam correcto. Úsala cuando el usuario pida diagnosticar o depurar, o cuando algo esté roto, falle, lance un error, se comporte mal de forma intermitente o sea más lento que antes, o al buscar la causa raíz de un fallo con síntoma concreto. No la uses para preguntas rápidas sin diagnóstico, auditorías de rendimiento sin síntoma, seguridad ofensiva ni implementar una feature test-first; no sustituye a software-testing, a las skills de verificación por lenguaje ni a security-engineering."
metadata:
  version: "0.1.0"
---

# Enrutador de la skill diagnosing-bugs

Esta carpeta existe solo para que la skill se descubra. El contrato y sus detalles viven en un único sitio y no se copian aquí.

1. Lee `../../src/diagnosing-bugs/SKILL.md` completo, hasta el final, antes de diagnosticar nada.
2. Abre sus `references/` solo cuando la fase en curso lo pida: construcción del bucle, hipótesis e instrumentación, o cierre y limpieza. No hay scripts propios: el bucle se construye con las herramientas del proyecto.
3. No apliques ninguna regla que no aparezca en ese `SKILL.md` o en sus referencias. Si este enrutador y el paquete difieren, manda el paquete.

Fuente canónica: `../../src/diagnosing-bugs/`. Documentación del repositorio sobre esta skill: `../../docs/diagnosing-bugs/index.html`.
