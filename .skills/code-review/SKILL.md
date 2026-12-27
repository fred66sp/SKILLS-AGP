---
name: code-review
description: "Revisa los cambios desde un punto fijo (commit, rama, tag o merge-base) en dos ejes separados: Standards (¿sigue el código los estándares documentados del repositorio y el baseline de smells de Fowler?) y Spec (¿cumple los requisitos de la spec de origen?). Lanza ambos ejes en subagentes en paralelo con contexto nuevo, cita cada hallazgo y presenta un informe sin fusionar ejes, con peor hallazgo por eje. Úsala cuando pidas revisar una rama, un PR, cambios en curso o «revisa desde X». No la uses para cazar bugs de ejecución, para probar comportamiento (software-testing), para auditar seguridad (security-engineering) ni para revisar todo el código base sin un diff."
metadata:
  version: "0.1.0"
---

# Enrutador de la skill code-review

Esta carpeta existe solo para que la skill se descubra. El contrato y sus detalles viven en un único sitio y no se copian aquí.

1. Lee `../../src/code-review/SKILL.md` completo, hasta el final, antes de revisar.
2. Abre sus `references/` solo cuando el paso en curso lo pida.
3. No apliques ninguna regla que no aparezca en ese `SKILL.md` o en sus referencias. Si este enrutador y el paquete difieren, manda el paquete.

Fuente canónica: `../../src/code-review/`.
