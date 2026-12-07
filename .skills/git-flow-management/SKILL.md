---
name: git-flow-management
description: "Gestiona y verifica operaciones Git con ceremonia proporcional al tamaño y al riesgo: permite el commit directo en main en tareas pequeñas y exige rama corta en las normales o complejas, conservando la política que el repositorio declare. Deja siempre los cambios preparados en el stage con un mensaje Conventional Commits en inglés y pide confirmación explícita antes de commitear, antes de borrar una rama ya integrada y antes de cualquier push. Úsala siempre que el agente vaya a realizar o planificar cualquier operación Git: ramas, commits, integraciones, releases, hotfixes, conflictos, publicación y recuperación. No la uses para operaciones ajenas a Git ni para migrar una política de ramas sin encargo explícito."
metadata:
  version: "1.0.1"
---

# Enrutador de la skill de operaciones Git

Esta carpeta existe solo para que la skill se descubra. El contrato y sus detalles viven en un único sitio y no se copian aquí.

1. Lee `../../src/git-flow-management/SKILL.md` completo, hasta el final, antes de proponer o ejecutar cualquier operación Git.
2. Abre sus `references/` solo cuando la operación concreta lo pida, y usa `scripts/verify-branch.sh` en lugar de reconstruir la comprobación a mano.
3. No apliques ninguna regla que no aparezca en ese `SKILL.md` o en sus referencias. Si este enrutador y el paquete difieren, manda el paquete.

Fuente canónica: `../../src/git-flow-management/`. Documentación del repositorio sobre esta skill: `../../docs/git-flow-management/index.html`.
