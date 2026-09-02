# Sistema de Cumplimiento PLD/FT — Memoria del Proyecto

Contexto para retomar este proyecto sin tener que re-investigar la normativa ni releer los PDF
originales. Léelo completo antes de tocar cualquier archivo de esta carpeta.

> **Última actualización de entendimiento:** análisis de Fiscalia (01/09/2026) sobre el nuevo
> Manual de Políticas Internas — ver `reference/Fiscalia_Nuevo_Manual_Politicas_Internas.pdf`.
> Esa lectura **corrigió y amplió** el entendimiento inicial. Las diferencias contra lo ya
> construido están en la sección "Brechas conocidas" — es lo primero que hay que atender.

## Qué es esto

Sistema de cumplimiento en materia de Prevención de Lavado de Dinero y Financiamiento al
Terrorismo (PLD/FT) para quien realiza Actividades Vulnerables en México, en respuesta a la
reforma de las Reglas de Carácter General de la LFPIORPI (DOF 07/08/2026): enfoque basado en
riesgos (EBR), debida diligencia reforzada de cliente y Beneficiario Controlador, y nuevas
obligaciones para proveedores de servicios de activos virtuales (PSAV).

El usuario pidió, en este orden: (1) plan de acción para un sistema digital, (2) metodología de
gestión de riesgos, (3) que el diseño cumpla Art. 37 y 37 Bis, y (4) construir la Fase 1 como
hoja de cálculo estructurada. La **Fase 2 (low-code) todavía no se ha construido**.

**Idea rectora de la reforma (no perder de vista):** el Manual dejó de ser un documento estándar
que reproduce la ley. Ahora debe describir *cómo opera realmente* el sistema de prevención, y el
sistema debe producir evidencia de que se cumple lo que el Manual dice. Un Manual genérico o
desalineado de la operación real es en sí mismo un riesgo: la discrepancia entre lo documentado y
lo ejecutado es evidencia de incumplimiento. Por eso el Excel y el Manual deben mantenerse
sincronizados — si cambia uno, cambia el otro.

## Fundamento legal (ya investigado — no re-buscar)

**LFPIORPI**
- **Art. 17** — cataloga las Actividades Vulnerables y fija, por fracción, umbral de identificación
  y umbral de Aviso (en UMA). Tabla en `reference/Umbrales_identificacion_y_aviso_PLD.pdf`.
- **Art. 32** — restricción de pago en efectivo o metales preciosos por encima de un límite en UMA,
  independiente del Art. 17 (8 fracciones). Tabla en `reference/Umbrales_efectivo_y_metales.pdf`.

**Reglas de Carácter General (reforma DOF 07/08/2026)**
- **Art. 10 Septies** — obliga a diseñar e implementar una metodología para identificar, analizar,
  entender, medir y **mitigar** los riesgos de operaciones, clientes, transacciones y canales. Su
  diseño debe estar en el Manual o en documento expresamente relacionado.
- **Art. 11** — los criterios, medidas y procedimientos de identificación, conocimiento,
  **verificación y actualización** deben formar parte del Manual. Desplaza el KYC documental hacia
  conocimiento *material* del cliente.
- **Art. 19** — el seguimiento y la acumulación de operaciones deben hacerse con **mecanismos
  automatizados**. El procedimiento del Manual debe corresponder exactamente a las reglas
  configuradas en el sistema.
- **Art. 23 Ter** — la política de conocimiento debe incluir procedimientos para monitorear
  operaciones, conocer el perfil, detectar desviaciones y **modificar el Grado de Riesgo**.
- **Art. 23 Quinquies** — criterios y procedimientos para identificar al Beneficiario Controlador.
- **Art. 26 Bis y 26 Bis 1** — nuevos Avisos por **sospecha** y por **hechos o indicios**, con
  plazo de **24 horas** desde que se identifican las circunstancias (exigibles conforme al régimen
  transitorio).
- **Art. 37** — Manual de Políticas Internas: debe explicar cómo se gestionan los riesgos conforme
  a los resultados de la metodología, contener (o referenciar) su diseño, y fijar el procedimiento
  y criterios de **apertura, limitación o terminación** de relaciones comerciales, congruentes con
  la metodología.
- **Art. 37 Bis** — 14 fracciones de contenido mínimo obligatorio. Texto completo en
  `reference/Manual_de_Politicas_Internas_LPLD_FT.pdf`. La matriz que mapea cada fracción a una
  hoja del sistema está en `plan-pld-ft.html`, sección 4.2.
- **Art. 37 Bis 1** — Grupos Empresariales: políticas centralizadas permitidas, pero cada
  integrante sigue obligado individualmente.
- **Art. 37 Bis 2** — operaciones que deliberadamente no se realizan: exención de establecer
  procedimientos, **siempre que quede expresamente documentado en el Manual**; si luego se decide
  realizarlas, las políticas deben incorporarse antes de la primera operación.
- **Art. 37 Bis 3** — el SAT puede ordenar modificaciones al Manual en supervisión.
- **Art. 39 Bis** — capacitación anual mínima; también rige selección de personal.
- Otros citados como relevantes por Fiscalia: **23 Bis, 23 Quáter, 41**.

**UMA** — sustituyó al salario mínimo como referencia (decreto DOF 16/07/2025). Valor 2026:
**$117.31 MXN/día**, vigente desde 01/02/2026; se actualiza cada febrero.

## Plazos clave

| Plazo | Qué aplica |
|---|---|
| **90 días naturales** desde alta y registro | Regla general para contar con el Manual (Art. 37). |
| **1 de marzo de 2027** | **Régimen transitorio**: quienes ya estaban registrados y habían agotado el plazo de 90 días deben tener el Manual **actualizado con la metodología EBR**. Es la fecha límite real para un sujeto obligado ya existente. |
| **Al menos cada 6 meses** | Reevaluación del Grado de Riesgo de cada cliente, con **mayor frecuencia mientras mayor sea el riesgo**. |
| **24 horas** | Avisos por sospecha (26 Bis) y por hechos o indicios (26 Bis 1), desde que se identifican las circunstancias. |
| **10 años** | Conservación de la información de la metodología de riesgos e históricos tecnológicos. |
| **5 años (mínimo)** | Conservación del dictamen de auditoría y sus papeles de trabajo. |
| **Anual** | Capacitación y auditoría (esta última evalúa **efectividad**, no solo existencia de políticas). |

## Reglas sustantivas que el sistema debe reflejar

- **Debida diligencia diferenciada:** Bajo = medidas simplificadas · Medio = expediente completo ·
  Alto = medidas reforzadas (información adicional sobre la actividad, mayor monitoreo,
  cuestionarios sobre **origen y destino de los recursos**).
- **PEP:** las **extranjeras** son, como mínimo, riesgo **alto**. Para las **mexicanas** deben
  existir factores adicionales que evalúen si su comportamiento transaccional es razonablemente
  congruente con sus ingresos, funciones y nivel de responsabilidad. Si una PEP además queda
  clasificada como alto riesgo, la operación requiere **aprobación de un directivo o equivalente**;
  si quien realiza la Actividad Vulnerable es persona física, debe documentar la razón por la que
  decidió operar.
- **Perfil transaccional** (Art. 23 Ter) debe construirse con: montos · número y frecuencia de
  operaciones · **origen y destino de los recursos** · información proporcionada por el cliente.
- **Beneficiario Controlador** (Art. 23 Quinquies) — cascada obligatoria, en este orden, para
  personas morales:
  1. persona física con **25% o más** del capital, directa o indirectamente;
  2. si no, quien ejerce **control por otros medios**;
  3. si tampoco, la persona física con la **posición administrativa de mayor jerarquía**.
  En fideicomisos, seguir la cadena de titularidad y control hasta el control efectivo. El Manual
  debe describir cómo se documenta la búsqueda y qué evidencia se conserva.
- **Confidencialidad:** prohibido informar a Clientes, Usuarias o terceros sobre referencias
  contenidas en Avisos, requerimientos de información y ciertas órdenes de aseguramiento. La
  información de la estructura de control del Beneficiario Controlador también es protegida.
- **Auditoría:** el Manual debe permitir identificar, por obligación: Obligación · Control ·
  Responsable · Evidencia · Supervisión · Auditoría · Acción correctiva.
- **Selección de personal:** debe valorarse calidad técnica, experiencia y honorabilidad, y
  recabarse declaraciones sobre antecedentes profesionales, delitos patrimoniales e
  inhabilitaciones. Va en el Manual o documento expresamente relacionado.
- **Capacitación:** debe definirse qué ocurre cuando una persona evaluada **no** obtiene
  resultados satisfactorios.

## ⚠️ Brechas conocidas entre la Fase 1 entregada y la reforma

Detectadas al incorporar el análisis de Fiscalia; **todavía no corregidas** en el Excel ni en
`plan-pld-ft.html` ni en la ficha técnica. Atender antes o junto con la Fase 2.

1. **Periodicidad de reevaluación — DEFECTO, no solo brecha.** El workbook calcula la próxima
   revisión como Alto = 1 año, Medio = 2 años, Bajo = 3 años. La regla es **al menos cada 6 meses
   para todos**, más frecuente a mayor riesgo. Corregir en `build_workbook.py`, hoja
   `03_Motor_Riesgo` columna K (la fórmula usa `EDATE`), y también en `plan-pld-ft.html`
   (sección 3.3) y en la ficha técnica si la menciona. Propuesta razonable: Alto = 3 meses,
   Medio = 6 meses, Bajo = 6 meses (nunca > 6).
2. **Perfil transaccional incompleto.** `02_Perfil_Operaciones` Tabla A captura monto esperado
   mín/máx, frecuencia y tipo de operación habitual. Falta **origen y destino de los recursos** y
   el campo de "información proporcionada por el cliente" que exige el Art. 23 Ter.
3. **Beneficiario Controlador sin cascada.** `01_Expedientes` sólo tiene nombre y % de
   participación. Falta el campo de **criterio aplicado** (25% / control por otros medios / mayor
   jerarquía), y evidencia documentada de la búsqueda.
4. **Sin reloj de 24 horas para Avisos por sospecha.** `04_Alertas` no distingue el tipo de Aviso
   ni calcula el vencimiento de 24 h de los Arts. 26 Bis y 26 Bis 1.
5. **PEP tratada de forma indiferenciada.** El motor fuerza a Alto a toda PEP. Es conservador y no
   incumple, pero conviene separar **PEP extranjera** (alto por definición) de **PEP mexicana**
   (evaluación de congruencia ingresos/funciones), y agregar el campo de **aprobación de directivo**
   con su justificación documentada.
6. **Conservación documental genérica.** Falta la **matriz de conservación por tipo de información**
   (10 años metodología/históricos, 5 años dictamen de auditoría y papeles de trabajo).
7. **Faltan capítulos en la estructura del Manual.** La estructura propuesta en `plan-pld-ft.html`
   tiene 15 capítulos; la recomendable son **17** (ver abajo) — faltan "Mecanismos automatizados" y
   "Selección de personal", y conviene separar Beneficiario Controlador como capítulo propio.
8. **Falta la fecha del 1 de marzo de 2027** en el plan y la ficha técnica; ambos sólo mencionan
   el plazo de 90 días, que no es el aplicable a un sujeto obligado ya registrado.

## Estructura recomendable del Manual (17 capítulos)

Propuesta de Fiscalia integrando Arts. 10 Septies, 23 Bis, 23 Ter, 23 Quáter, 23 Quinquies, 37,
37 Bis, 39 Bis y 41. No aparece literal en las reglas, pero ordena todo lo exigido:

1. Objeto y alcance · 2. Gobierno y responsabilidades · 3. Enfoque Basado en Riesgos ·
4. Identificación del cliente · 5. Beneficiario Controlador · 6. Clasificación de riesgo ·
7. Conocimiento y Perfil transaccional · 8. PEP y clientes de alto riesgo · 9. Alertas ·
10. Avisos e Informes · 11. Listas y mecanismos preventivos · 12. Mecanismos automatizados ·
13. Conservación y confidencialidad · 14. Capacitación · 15. Selección de personal ·
16. Auditoría y control interno · 17. Actualización del Manual.

**Dato importante ya resuelto:** el Art. 17 fracc. VI (identificación 805 UMA / aviso 1,605 UMA
para metales/joyería) y el Art. 32 fracc. III (límite de pago en efectivo 3,210 UMA para el mismo
tipo de bien) son **dos topes independientes con consecuencias distintas** — superar el primero
obliga a identificar/avisar; superar el segundo prohíbe liquidar en efectivo. El sistema los trata
por separado en `06_Efectivo_Metales`. No confundirlos si se pide ajustar montos.

## Archivos de este proyecto

| Archivo | Qué es |
|---|---|
| `plan-pld-ft.html` | Fuente del artifact "Plan de Cumplimiento PLD/FT" (publicado en claude.ai/code/artifact). Plan de acción, metodología de riesgo y matriz Art. 37 Bis I–XIV. Documento de diseño de referencia. **Pendiente de actualizar** con las brechas 1, 7 y 8. |
| `build_workbook.py` | Script Python (openpyxl) que **genera** el .xlsx desde cero. Fuente de verdad del layout: pesos, indicadores, tablas de umbrales, fórmulas. Para modificar el Excel, **edita este script y vuelve a correrlo**; no edites el .xlsx a mano. |
| `Sistema_PLD_FT_Fase1_Hoja_Calculo.xlsx` | Entregable Fase 1. 9 hojas, ~3,300 fórmulas, verificado sin errores. **Contiene el defecto de periodicidad (brecha 1).** |
| `ficha_tecnica.html` / `Ficha_Tecnica_Sistema_PLD_FT.pdf` | Ficha técnica de 3 páginas en lenguaje simple para alguien sin conocimiento previo del proceso. |
| `html_to_pdf.py` | Convierte HTML de esta carpeta a PDF vía Chromium headless (Playwright). |
| `reference/*.pdf` | Fuentes primarias: manual de políticas (Art. 37/37 Bis), tablas de umbrales Art. 17 y Art. 32, y el análisis de Fiscalia sobre el nuevo Manual. |

## Estructura del Excel (9 hojas)

1. **Portada** — índice y convención de color (azul = captura, negro = fórmula, amarillo = parámetro).
2. **00_Parametros** (Módulo 3) — pesos de los 4 factores (Cliente 30% / Producto 25% / Canal 15% /
   Geográfico 30%), catálogo de 12 indicadores con 3 niveles (1/3/5), bandas (Bajo 20–45 /
   Medio 46–70 / Alto 71–100), tablas de umbrales Art. 17 y Art. 32, y todos los rangos con nombre
   (`Peso_*`, `Banda_*`, `List_*`, `Tabla_Art17`, `Tabla_Art32`, `Umbral_*_FraccVI_UMA`, `Valor_UMA`).
3. **01_Expedientes** (Módulo 1) — expediente por cliente; los 12 indicadores son dropdowns cuyo
   texto empieza con el dígito de puntaje (`"1 - ..."`), y el motor lo extrae con
   `VALUE(LEFT(celda,1))`. Columnas Y/Z jalan de `03_Motor_Riesgo` por INDEX/MATCH.
4. **02_Perfil_Operaciones** (Módulo 2) — Tabla A: perfil esperado. Tabla B: bitácora con detección
   de desviación y acumulación mensual en UMA contra el umbral de Aviso de la fracción aplicable.
5. **03_Motor_Riesgo** (Módulo 4) — puntaje ponderado 0–100 y banda, con overrides automáticos a
   "Alto" (veto, no promedio): PEP, coincidencia en lista de bloqueados, exceso en
   `06_Efectivo_Metales`, o indicador geográfico en nivel 5. Columna K = próxima revisión
   (**fórmula a corregir, brecha 1**); columna P = fecha de calificación, manual.
6. **04_Alertas** (Módulo 5) — flujo Pendiente → En revisión → Desestimada/Escalada → Aviso generado.
7. **05_Listas_PEP** (Módulo 5) — tablas de PEP y de personas bloqueadas; el motor las cruza por
   `COUNTIF` con coincidencia exacta de texto (limitación conocida: no hace fuzzy matching).
8. **06_Efectivo_Metales** (Módulo 6) — aplica los dos topes independientes por operación.
9. **07_Dashboard** — conteos en vivo sobre las demás hojas.

Incluye 2 clientes de ejemplo (`CLI-0001`, `CLI-0002`, marcados "EJEMPLO") que ejercitan el flujo
completo — uno cae en Bajo, el otro se dispara a Alto por exceder el límite de efectivo en metales.
Borrarlos antes de producción.

## Gotchas del entorno (ya resueltos una vez — no re-diagnosticar)

- **`libreoffice-calc` no viene preinstalado**, solo `libreoffice-core`. Sin él, el `recalc.py` del
  skill `xlsx` **cuelga indefinidamente sin dar error**. Fix: `apt-get install -y libreoffice-calc`.
- **Fechas de ejemplo deben ser objetos `datetime.date`**, nunca strings `"2026-07-10"` — un string
  en celda de fecha rompe `YEAR()`/`MONTH()` con `#VALUE!` al recalcular.
- **`SUMPRODUCT` no puede multiplicar contra una columna cuyo resultado de fórmula es `""`** en
  filas vacías. Referencia la columna de entrada cruda (numéricamente 0 si está vacía) en vez de la
  columna calculada.
- **PDF desde HTML**: no hay `weasyprint` ni el paquete `playwright` (Python), pero Chromium sí está
  en `/opt/pw-browsers/`. Instala `pip install playwright` (no ejecutes `playwright install`) y lanza
  con `executable_path` explícito — revisa `ls /opt/pw-browsers` para el nombre exacto de la carpeta
  (era `chromium-1194/chrome-linux/chrome`) antes de asumirlo.

## Próximos pasos

1. **Corregir las 8 brechas** de arriba, empezando por la periodicidad (defecto real en un
   entregable ya en manos del usuario).
2. **Fase 2 (low-code)**: aún no iniciada. Debe replicar la misma metodología, umbrales y reglas de
   override — no rediseñar desde cero. Considerar que el Art. 19 exige mecanismos automatizados para
   seguimiento y acumulación, lo que refuerza el caso de la Fase 2.
3. Pendiente de confirmar con el usuario: fracciones del Art. 17 aplicables a su empresa, si forma
   parte de un Grupo Empresarial (Art. 37 Bis 1), si hay operaciones que deliberadamente no realiza
   (Art. 37 Bis 2, hay que documentarlas), y validación de pesos/bandas de la metodología.
