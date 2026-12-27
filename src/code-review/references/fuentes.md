# Fuentes y límites

Material de mantenimiento y auditoría de la skill; no se lee durante una revisión.

## Inspiración

La revisión en dos ejes y el baseline de smells adaptan la idea de `code-review` de [mattpocock/skills](https://github.com/mattpocock/skills) (MIT), reescrita a la convención de este repositorio: contrato para agentes en castellano, referencias planas y sin scripts propios.

El baseline de smells procede de la lista de *code smells* del capítulo 3 de *Refactoring* de Martin Fowler (1999; 2.ª edición, 2018).

## Límites declarados

- El informe es una lista de pistas, no una prueba: los subagentes producen hipótesis. Cada hallazgo debe citar su regla, smell o línea de spec para poder comprobarse antes de actuar sobre él.
- El eje Standards evalúa lo documentado y el juicio de smells; no mide corrección ni ejecuta la suite. Eso corresponde a `software-testing` y a las skills de verificación por lenguaje.
- El eje Spec solo puede ser tan preciso como la spec de origen; sin spec se omite.
- El juicio sobre smells no converge: una nueva pasada puede producir hallazgos nuevos. Trata el informe como pistas con cita, no como un bucle hasta quedar limpio.
- Revisar no modifica el código, no hace commits y no sustituye una auditoría de seguridad (`security-engineering`).
