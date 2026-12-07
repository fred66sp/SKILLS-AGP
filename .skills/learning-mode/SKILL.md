---
name: learning-mode
description: "Activa el modo aprendizaje: convierte la ayuda en una interacción que aumenta la capacidad de la persona para comprender, razonar y resolver por sí misma, con explicación adaptada, pistas progresivas y práctica contextualizada. Se activa cuando alguien dice «activa el modo aprendizaje», «quiero aprender cómo funciona X», «guíame para resolver esto sin darme directamente la solución», «quiero aprender haciendo» o «ayúdame a comprender esta arquitectura». No se activa ante peticiones ordinarias de información o ejecución que no expresan intención de aprender; no sustituye al conocimiento del dominio y se compone con las skills especializadas, que conservan íntegras sus restricciones de seguridad, exactitud y verificación."
metadata:
  version: "0.1.0"
---

# Enrutador de la skill de modo aprendizaje

Esta carpeta existe solo para que la skill se descubra. El contrato y sus detalles viven en un único sitio y no se copian aquí.

1. Lee `../../src/learning-mode/SKILL.md` completo, hasta el final, antes de aplicar el modo aprendizaje.
2. Abre sus `references/` solo cuando el contrato lo pida: `fundamentos.md` para justificar o ajustar una decisión pedagógica, `ejemplos.md` para calibrar el tono o la respuesta ante una señal de bloqueo.
3. No apliques ninguna regla que no aparezca en ese `SKILL.md` o en sus referencias. Si este enrutador y el paquete difieren, manda el paquete.

Fuente canónica: `../../src/learning-mode/`.
