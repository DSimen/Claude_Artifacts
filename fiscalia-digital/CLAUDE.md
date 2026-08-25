# Fiscalia Digital Transformation

Task manager (artefacto publicado en claude.ai) para ejecutar y dar seguimiento al
**Plan de Transformación Digital de un despacho fiscal boutique** (12 personas, 30 años).

- `index.html` — la aplicación completa (un solo archivo, sin dependencias externas salvo Google Fonts).
- `plan-origen.md` — el documento fuente del que se derivó el contenido de las 7 fases.
- Artefacto: https://claude.ai/code/artifact/770ec346-71b7-45b4-9d68-7a04725f558e

## Cómo está armado

- `PLAN` (JS) contiene el contenido fijo: 7 fases (Fase 0 a Fase 6), sus subpasos y los
  entregables de cada fase como puntos verificables. Editar aquí cambia el plan.
- `<script type="application/json" id="app-state">` guarda **solo el estado del usuario**:
  checks, bloqueos, responsable, fecha objetivo, anotaciones, respuestas y bitácora de consultas.
- Persistencia: la capacidad `artifact` republica la página con el estado inyectado en ese bloque
  (compare-and-set; el conflicto recarga la vista). Si la vista es de solo lectura o no hay runtime,
  cae a `localStorage` y lo indica en la barra superior.
- Exportación: capacidad `downloads` (reporte Markdown); si no está disponible, copia al portapapeles.

## Al republicar

Publicar con el mismo `file_path` conserva la URL. Republicar desde otra conversación exige pasar
`url`. Si se edita `index.html` fuera de la app, el bloque `app-state` del archivo local es la
semilla — el estado vivo está en la versión publicada.
