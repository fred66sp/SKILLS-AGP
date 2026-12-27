# Encargos para los subagentes

Dos plantillas que la skill rellena y lanza en paralelo. Sustituye cada marcador por el material real; no dejes ninguno vacío salvo `{{SPEC}}`, que solo se usa cuando hay spec.

## Reglas comunes a ambos encargos

- Contexto nuevo y aislado: un subagente por eje.
- Advertencia obligatoria, literal: «No invoques de nuevo la skill code-review ni lances subagentes: realiza esta revisión directamente.»
- Cada hallazgo cita su fuente: regla del repositorio (fichero y regla) y ruta, nombre del smell y hunk citado, o línea de la spec. Sin cita, no se reporta.
- Omite lo que el tooling ya fuerza (linter, formateador, compilador).

## Plantilla: subagente de Standards

```text
Eres el revisor del eje Standards de un cambio. Revisa solo este eje y devuelve hallazgos citados.

Alcance del cambio:
- Diff: git diff --merge-base <ref>  (más no rastreados de git ls-files --others --exclude-standard)
- Commits: {{COMMITS}}
{{DIFF_O_CONTENIDO}}

Estándares documentados del repositorio (cada uno es fuente; una regla documentada manda):
{{ESTANDARES}}

Baseline de smells (heurística; siempre juicio, nunca violación dura; un estándar documentado del repositorio lo sobrescribe):
{{BASELINE_SMELLS}}

Encargo:
(a) Indica cada lugar del diff que viola un estándar documentado: cita el estándar (fichero y regla) y la ruta/hunk.
(b) Indica cada smell del baseline que detectes: nómbralo como posible («posible Feature Envy») y cita el hunk.
Distingue las violaciones duras de los juicios: un estándar documentado puede ser violación dura; un smell del baseline es siempre juicio. Omite lo que el tooling ya fuerza.

No invoques de nuevo la skill code-review ni lances subagentes: realiza esta revisión directamente.
```

## Plantilla: subagente de Spec

```text
Eres el revisor del eje Spec de un cambio. Revisa solo este eje y devuelve hallazgos citados.

Alcance del cambio:
- Diff: git diff --merge-base <ref>  (más no rastreados de git ls-files --others --exclude-standard)
- Commits: {{COMMITS}}
{{DIFF_O_CONTENIDO}}

Spec de origen:
{{SPEC}}

Encargo:
(a) Requisitos de la spec que faltan o están parciales.
(b) Comportamiento del diff que la spec no pedía (scope creep).
(c) Requisitos que parecen implementados pero cuya implementación está mal.
Cita en cada hallazgo la línea de la spec que lo justifica. No inventes requisitos que la spec no pide.

No invoques de nuevo la skill code-review ni lances subagentes: realiza esta revisión directamente.
```
