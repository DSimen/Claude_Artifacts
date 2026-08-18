# Sistema de Cumplimiento PLD/FT — Memoria del Proyecto

Contexto para retomar este proyecto sin tener que re-investigar la normativa ni releer los PDF
originales. Léelo completo antes de tocar cualquier archivo de esta carpeta.

## Qué es esto

Sistema de cumplimiento en materia de Prevención de Lavado de Dinero y Financiamiento al
Terrorismo (PLD/FT) para quien realiza Actividades Vulnerables en México, en respuesta a la
reforma de las Reglas de Carácter General (DOF 07/08/2026) que modificó el marco de la LFPIORPI:
enfoque basado en riesgo (EBR), debida diligencia reforzada de cliente y beneficiario controlador,
y nuevas obligaciones para proveedores de servicios de activos virtuales (PSAV).

El usuario pidió, en este orden: (1) un plan de acción para un sistema digital, (2) una
metodología de gestión de riesgos, (3) que el diseño cumpla el Art. 37 y 37 Bis de las Reglas, y
(4) construir la Fase 1 como hoja de cálculo estructurada (antes de pasar a una solución low-code
en Fase 2, que **todavía no se ha construido**).

## Fundamento legal (ya investigado — no re-buscar)

- **LFPIORPI Art. 17** — cataloga las Actividades Vulnerables y fija, por fracción, el umbral de
  identificación y el umbral de Aviso (en UMA). Tabla completa capturada en
  `reference/Umbrales_identificacion_y_aviso_PLD.pdf` (fuente: `sppld.sat.gob.mx/pld/interiores/umbrales.html`).
- **LFPIORPI Art. 32** — restricción/prohibición de pago en efectivo o metales preciosos por
  encima de un límite en UMA, independiente del Art. 17 (8 fracciones). Tabla en
  `reference/Umbrales_efectivo_y_metales.pdf` (fuente: `sppld.sat.gob.mx/pld/interiores/restriccion.html`).
- **Reglas de Carácter General, Art. 37** — obliga a tener Manual de Políticas Internas a los 90
  días naturales del alta, incluyendo el diseño completo de la metodología de riesgo.
- **Reglas de Carácter General, Art. 37 Bis** — 14 fracciones (I–XIV) que son el contenido mínimo
  obligatorio del Manual. Texto completo en `reference/Manual_de_Politicas_Internas_LPLD_FT.pdf`.
  El diseño de las 6 hojas del sistema se hizo para que cada fracción tenga una hoja/columna que
  la sustente — ver la matriz de cumplimiento dentro de `plan-pld-ft.html`, sección 4.2.
- **UMA** — sustituyó a "salario mínimo" como referencia desde el decreto DOF 16/07/2025. Valor
  2026: **$117.31 MXN/día** (vigente desde 01/02/2026, se actualiza cada febrero).

**Dato importante ya resuelto:** el Art. 17 fracc. VI (identificación 805 UMA / aviso 1,605 UMA
para metales/joyería) y el Art. 32 fracc. III (límite de pago en efectivo 3,210 UMA para el mismo
tipo de bien) son **dos topes independientes con consecuencias distintas** — superar el primero
obliga a identificar/avisar; superar el segundo prohíbe liquidar en efectivo. El sistema los trata
por separado en la hoja `06_Efectivo_Metales`. No confundirlos si se pide ajustar montos.

## Archivos de este proyecto

| Archivo | Qué es |
|---|---|
| `plan-pld-ft.html` | Fuente del artifact "Plan de Cumplimiento PLD/FT" (publicado en claude.ai/code/artifact). Contiene el plan de acción completo, la metodología de riesgo (4 factores, indicadores, bandas, mitigantes) y la matriz Art. 37 Bis I–XIV. Es el documento de diseño de referencia — si algo en el Excel no está claro, la explicación en prosa está aquí. |
| `build_workbook.py` | Script Python (openpyxl) que **genera** `Sistema_PLD_FT_Fase1_Hoja_Calculo.xlsx` desde cero. Fuente de verdad del layout: pesos, catálogo de indicadores, tablas de umbrales, fórmulas de cada hoja. Para modificar el Excel, **edita este script y vuelve a correrlo** — no edites el .xlsx a mano si el cambio debe persistir/documentarse. |
| `Sistema_PLD_FT_Fase1_Hoja_Calculo.xlsx` | El entregable Fase 1. 9 hojas, ~3,300 fórmulas, verificado sin errores. Ver estructura abajo. |
| `ficha_tecnica.html` / `Ficha_Tecnica_Sistema_PLD_FT.pdf` | Ficha técnica de 3 páginas en lenguaje simple (glosario, fundamento legal, qué hace cada pestaña, cómo se calcula el riesgo) para alguien sin conocimiento previo del proceso. |
| `html_to_pdf.py` | Script que convierte cualquier HTML de esta carpeta a PDF vía Chromium headless (Playwright). Ver "Gotchas del entorno" abajo — necesita ruta explícita al ejecutable. |
| `reference/*.pdf` | Los 3 PDF que el usuario subió originalmente (manual de políticas de referencia, y las dos tablas de umbrales del portal SAT). Ya están extraídos e incorporados a `plan-pld-ft.html` y `build_workbook.py`; solo hace falta releerlos si se necesita un dato que no quedó capturado. |

## Estructura del Excel (9 hojas)

1. **Portada** — índice, convención de color (azul=captura, negro=fórmula, amarillo=parámetro clave).
2. **00_Parametros** (Módulo 3) — pesos de los 4 factores (Cliente 30% / Producto 25% / Canal 15% /
   Geográfico 30%), catálogo de 12 indicadores con 3 niveles cada uno (1/3/5), bandas de riesgo
   (Bajo 20–45 / Medio 46–70 / Alto 71–100), tablas completas de umbrales Art. 17 y Art. 32, y
   todos los rangos con nombre (`Peso_*`, `Banda_*`, `List_*`, `Tabla_Art17`, `Tabla_Art32`,
   `Umbral_Ident_FraccVI_UMA`, `Umbral_Aviso_FraccVI_UMA`, `Valor_UMA`) que usan las demás hojas.
3. **01_Expedientes** (Módulo 1) — expediente por cliente; los 12 indicadores son dropdowns cuyo
   texto empieza con el dígito de puntaje (`"1 - ..."`, `"3 - ..."`, `"5 - ..."`) — el motor de
   riesgo extrae el puntaje con `VALUE(LEFT(celda,1))`. Columnas Y/Z (Grado de Riesgo Vigente /
   Próxima Revisión) jalan en vivo desde `03_Motor_Riesgo` vía INDEX/MATCH por ID Cliente.
4. **02_Perfil_Operaciones** (Módulo 2) — Tabla A: perfil esperado por cliente. Tabla B: bitácora
   de operaciones que detecta desviación de perfil y acumula montos mensuales en UMA contra el
   umbral de Aviso de la fracción Art. 17 aplicable a cada cliente.
5. **03_Motor_Riesgo** (Módulo 4) — calcula el puntaje ponderado 0–100 y la banda, con overrides
   automáticos a "Alto" (nunca se promedian, son veto): PEP (manual o coincidencia con
   `05_Listas_PEP`), coincidencia en lista de bloqueados, exceso en `06_Efectivo_Metales`, o
   indicador geográfico en su nivel máximo (5). Próxima revisión: Alto=1 año, Medio=2 años,
   Bajo=3 años (columna P = fecha de calificación, se actualiza manualmente en cada recalificación).
6. **04_Alertas** (Módulo 5) — bandeja con flujo Pendiente → En revisión → Desestimada/Escalada →
   Aviso generado.
7. **05_Listas_PEP** (Módulo 5) — tabla de PEP y tabla de personas bloqueadas/de interés; el motor
   de riesgo las cruza automáticamente contra el nombre del cliente (`COUNTIF`, coincidencia
   exacta de texto — limitación conocida, no hace fuzzy matching).
8. **06_Efectivo_Metales** (Módulo 6) — aplica los dos topes independientes (ver nota normativa
   arriba) por cada operación en efectivo/metales.
9. **07_Dashboard** — conteos en vivo (COUNTIF/COUNTIFS) sobre todas las demás hojas.

Incluye 2 clientes de ejemplo (`CLI-0001`, `CLI-0002`, marcados "EJEMPLO") que ejercitan el flujo
completo de extremo a extremo — uno cae en Bajo, el otro se dispara a Alto por exceder el límite
de efectivo en metales preciosos. Bórralos antes de usar en producción.

## Gotchas del entorno (ya resueltos una vez — no perder tiempo re-diagnosticando)

- **`libreoffice-calc` no viene preinstalado** en el contenedor de este entorno, solo
  `libreoffice-core`. Sin él, `scripts/recalc.py` del skill `xlsx` cuelga indefinidamente (no da
  error, simplemente no responde) al intentar recalcular. Fix: `apt-get install -y libreoffice-calc`
  antes de correr `recalc.py`.
- **Fechas de ejemplo deben ser objetos `datetime.date`**, nunca strings `"2026-07-10"` — un
  string en una celda de fecha rompe `YEAR()`/`MONTH()` en fórmulas con `#VALUE!` al recalcular.
- **`SUMPRODUCT` no puede multiplicar contra una columna cuyo resultado de fórmula es `""`** en
  filas vacías (p. ej. una columna "Monto en UMA" que hace `=IF(F="","",F/UMA)`). Si necesitas
  sumar/acumular esa columna con `SUMPRODUCT`, referencia la columna de entrada cruda (que es
  numéricamente 0 si está vacía) en vez de la columna calculada con texto `""`.
- **PDF desde HTML**: no hay `weasyprint` ni el paquete `playwright` (Python) preinstalados, pero
  el navegador Chromium sí (`/opt/pw-browsers/`, variable `PLAYWRIGHT_BROWSERS_PATH`). Instala
  `pip install playwright` (no ejecutes `playwright install`, ya está el navegador) y lanza con
  `executable_path` explícito porque la versión del paquete pip puede no coincidir con la carpeta
  de Chromium instalada — revisa `ls /opt/pw-browsers` para confirmar el nombre exacto de la
  carpeta (era `chromium-1194/chrome-linux/chrome` en la última corrida) antes de asumirlo.

## Qué falta / próximos pasos

- **Fase 2 (low-code)**: aún no iniciada. Debe replicar la misma metodología, mismos umbrales y
  mismas reglas de override — no rediseñar desde cero.
- Pendiente de confirmar con el usuario: catálogo exacto de fracciones del Art. 17 que le aplican
  a su empresa, si forma parte de un Grupo Empresarial (activaría Art. 37 Bis 1), y validación de
  los pesos/bandas de la metodología (son punto de partida razonable, no una cifra fija en ley).
