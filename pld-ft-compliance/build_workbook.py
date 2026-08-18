import datetime
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.comments import Comment

# ---------------------------------------------------------------------------
# Palette (mirrors the published compliance-plan artifact)
# ---------------------------------------------------------------------------
NAVY = "1E3A5F"
OXBLOOD = "7A1F2B"
GREY_HEAD = "3D4A42"
LOW = "2F7A4F"
MED = "96690B"
HIGH = "A63232"
LOW_SOFT = "E3F0E7"
MED_SOFT = "F5EBD6"
HIGH_SOFT = "F5E2E2"
INPUT_BLUE = "0000FF"
YELLOW_FILL = "FFF2AE"
LIGHT_GREY = "F2F2F0"
WHITE = "FFFFFF"

FONT_NAME = "Arial"

def hf(size=10, bold=True, color=WHITE):
    return Font(name=FONT_NAME, size=size, bold=bold, color=color)

def bf(size=10, bold=False, color="000000", italic=False):
    return Font(name=FONT_NAME, size=size, bold=bold, color=color, italic=italic)

def input_font(size=10, bold=False):
    return Font(name=FONT_NAME, size=size, bold=bold, color=INPUT_BLUE)

def fill(hexcolor):
    return PatternFill("solid", fgColor=hexcolor)

THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

def style_header_row(ws, row, col_start, col_end, color=NAVY):
    for c in range(col_start, col_end + 1):
        cell = ws.cell(row=row, column=c)
        cell.font = hf()
        cell.fill = fill(color)
        cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        cell.border = BORDER

def set_col_widths(ws, widths):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

def title_block(ws, title, subtitle, color=NAVY, end_col="H"):
    ws.merge_cells(f"A1:{end_col}1")
    c = ws["A1"]
    c.value = title
    c.font = Font(name=FONT_NAME, size=14, bold=True, color=WHITE)
    c.fill = fill(color)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 28
    ws.merge_cells(f"A2:{end_col}2")
    c2 = ws["A2"]
    c2.value = subtitle
    c2.font = Font(name=FONT_NAME, size=9, italic=True, color="4B584C")
    ws.row_dimensions[2].height = 16

NAMED_RANGES = {}
def named(wb, name, ref):
    wb.defined_names[name] = DefinedName(name, attr_text=ref)
    NAMED_RANGES[name] = ref
    return ref

def add_list_dv(ws, list_name, cell_range, allow_blank=True):
    dv = DataValidation(type="list", formula1=NAMED_RANGES[list_name], allow_blank=allow_blank, showDropDown=False)
    dv.error = "Selecciona un valor de la lista."
    dv.errorTitle = "Valor invalido"
    ws.add_data_validation(dv)
    dv.add(cell_range)
    return dv

# ===========================================================================
wb = Workbook()
wb.remove(wb.active)

# ===========================================================================
# SHEET 0: PORTADA
# ===========================================================================
ws = wb.create_sheet("Portada")
ws.sheet_view.showGridLines = False
ws.sheet_properties.tabColor = GREY_HEAD
set_col_widths(ws, {"A": 3, "B": 34, "C": 70})

ws.merge_cells("B2:C2")
ws["B2"] = "Sistema de Cumplimiento PLD/FT — Fase 1"
ws["B2"].font = Font(name=FONT_NAME, size=18, bold=True, color=NAVY)
ws.merge_cells("B3:C3")
ws["B3"] = "Hoja de cálculo estructurada — MVP conforme al Plan de Cumplimiento PLD/FT"
ws["B3"].font = Font(name=FONT_NAME, size=11, italic=True, color="4B584C")

ws["B5"] = "Checkpoint"
ws["B5"].font = Font(name=FONT_NAME, size=10, bold=True, color=OXBLOOD)
ws.merge_cells("B6:C6")
ws["B6"] = ("Esta es la Fase 1 (MVP) del plan de acción: hoja de cálculo con los seis módulos, la metodología de riesgo "
            "parametrizada y los umbrales normativos vigentes. Es el checkpoint acordado antes de pasar a una solución low-code (Fase 2).")
ws["B6"].alignment = Alignment(wrap_text=True, vertical="top")
ws.row_dimensions[6].height = 45

rows = [
    ("Hoja", "Contenido"),
    ("00_Parametros", "Módulo 3 — pesos de riesgo, catálogo de indicadores, bandas y umbrales normativos (Art. 17 y 32 LFPIORPI). Editar solo celdas azules."),
    ("01_Expedientes", "Módulo 1 — expediente único por cliente: identificación, beneficiario controlador, indicadores de riesgo, PEP, vigencia documental."),
    ("02_Perfil_Operaciones", "Módulo 2 — perfil transaccional esperado por cliente y bitácora de operaciones con detección de desviación."),
    ("03_Motor_Riesgo", "Módulo 4 — calcula el grado de riesgo de cada cliente aplicando la metodología del Módulo 3, con overrides automáticos."),
    ("04_Alertas", "Módulo 5 — bandeja de alertas (riesgo alto, PEP, listas, desviación de perfil, exceso de efectivo) con flujo de resolución."),
    ("05_Listas_PEP", "Módulo 5 — listas de Personas Políticamente Expuestas y personas de interés/bloqueadas para depuración."),
    ("06_Efectivo_Metales", "Módulo 6 — monitoreo de operaciones en efectivo y metales preciosos contra los dos topes normativos (identificación/aviso y restricción al pago)."),
    ("07_Dashboard", "Tablero de control: clientes por grado de riesgo, alertas abiertas, documentos por vencer, operaciones que exceden el límite de efectivo."),
]
r = 9
ws.cell(row=r, column=2, value=rows[0][0]).font = Font(name=FONT_NAME, size=10, bold=True, color=WHITE)
ws.cell(row=r, column=3, value=rows[0][1]).font = Font(name=FONT_NAME, size=10, bold=True, color=WHITE)
for c in (2, 3):
    ws.cell(row=r, column=c).fill = fill(NAVY)
    ws.cell(row=r, column=c).border = BORDER
for name, desc in rows[1:]:
    r += 1
    ws.cell(row=r, column=2, value=name).font = Font(name=FONT_NAME, size=10, bold=True)
    ws.cell(row=r, column=3, value=desc).font = bf()
    ws.cell(row=r, column=3).alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(row=r, column=2).alignment = Alignment(vertical="top")
    for c in (2, 3):
        ws.cell(row=r, column=c).border = BORDER
    ws.row_dimensions[r].height = 30

r += 2
ws.cell(row=r, column=2, value="Convención de color").font = Font(name=FONT_NAME, size=10, bold=True, color=OXBLOOD)
r += 1
legend = [
    ("Texto azul", "Celda de captura — dato que tú/tu equipo debe llenar o editar."),
    ("Texto negro", "Fórmula — no editar, se recalcula sola."),
    ("Relleno amarillo", "Parámetro clave de la metodología (pesos, bandas, UMA)."),
    ("Fila 'EJEMPLO'", "Datos ilustrativos — bórralos antes de usar la hoja en producción."),
]
for label, desc in legend:
    ws.cell(row=r, column=2, value=label).font = Font(name=FONT_NAME, size=9, bold=True)
    ws.cell(row=r, column=3, value=desc).font = bf(size=9)
    r += 1

r += 1
ws.cell(row=r, column=2, value="Fuente normativa").font = Font(name=FONT_NAME, size=10, bold=True, color=OXBLOOD)
r += 1
ws.merge_cells(f"B{r}:C{r+2}")
ws.cell(row=r, column=2, value=("Art. 37 y 37 Bis de las Reglas de Carácter General (reforma DOF 07/08/2026) y umbrales del Portal de "
        "Prevención de Lavado de Dinero, SAT (https://sppld.sat.gob.mx), conforme a la reforma LFPIORPI publicada en el DOF el 16/07/2025."))
ws.cell(row=r, column=2).alignment = Alignment(wrap_text=True, vertical="top")

print("Portada OK")

# ===========================================================================
# SHEET 1: 00_Parametros  (Modulo 3)
# ===========================================================================
ws = wb.create_sheet("00_Parametros")
ws.sheet_properties.tabColor = GREY_HEAD
set_col_widths(ws, {"A": 20, "B": 34, "C": 46, "D": 14, "E": 34, "F": 14, "G": 16, "H": 34})
ws.sheet_view.showGridLines = False

title_block(ws, "Parametros de la Metodologia de Gestion de Riesgos",
            "Modulo 3 - Solo edita las celdas en azul. Diseno completo de la metodologia: Plan de Cumplimiento PLD/FT, seccion 3.")

# --- UMA ---------------------------------------------------------------
ws["A4"] = "Constante UMA"
ws["A4"].font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
ws["A5"] = "Valor UMA vigente (MXN/dia)"
ws["A5"].font = bf(bold=True)
ws["B5"] = 117.31
ws["B5"].font = input_font(bold=True)
ws["B5"].fill = fill(YELLOW_FILL)
ws["B5"].number_format = '"$"#,##0.00'
ws["B5"].border = BORDER
ws["C5"] = "Actualizar cada febrero con el valor publicado por INEGI en el DOF."
ws["C5"].font = bf(size=9, italic=True)
named(wb, "Valor_UMA", "'00_Parametros'!$B$5")

# --- Pesos de factores ---------------------------------------------------
ws["A7"] = "Pesos de los Factores de Riesgo"
ws["A7"].font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
ws["A8"] = "Factor"; ws["B8"] = "Peso"
style_header_row(ws, 8, 1, 2, color=NAVY)
factores = [("Cliente", 0.30), ("Producto / Actividad Vulnerable", 0.25),
            ("Canal de Distribucion", 0.15), ("Geografico", 0.30)]
r0 = 9
for i, (f, w) in enumerate(factores):
    rr = r0 + i
    ws.cell(row=rr, column=1, value=f).font = bf()
    c = ws.cell(row=rr, column=2, value=w)
    c.font = input_font(); c.fill = fill(YELLOW_FILL); c.number_format = "0%"; c.border = BORDER
    ws.cell(row=rr, column=1).border = BORDER
rr_total = r0 + len(factores)
ws.cell(row=rr_total, column=1, value="Total").font = bf(bold=True)
tot = ws.cell(row=rr_total, column=2, value=f"=SUM(B{r0}:B{r0+len(factores)-1})")
tot.font = bf(bold=True); tot.number_format = "0%"; tot.border = BORDER
ws.cell(row=rr_total, column=1).border = BORDER
ws.conditional_formatting.add(f"B{rr_total}",
    CellIsRule(operator="notEqual", formula=["1"], fill=fill(HIGH_SOFT)))
named(wb, "Peso_Cliente", f"'00_Parametros'!$B${r0}")
named(wb, "Peso_Producto", f"'00_Parametros'!$B${r0+1}")
named(wb, "Peso_Canal", f"'00_Parametros'!$B${r0+2}")
named(wb, "Peso_Geografico", f"'00_Parametros'!$B${r0+3}")

# --- Bandas de riesgo ------------------------------------------------------
rb = rr_total + 2
ws.cell(row=rb, column=1, value="Bandas de Riesgo").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
rb += 1
ws.cell(row=rb, column=1, value="Banda"); ws.cell(row=rb, column=2, value="Puntaje minimo"); ws.cell(row=rb, column=3, value="Puntaje maximo")
style_header_row(ws, rb, 1, 3, color=NAVY)
bandas = [("Bajo", 20, 45, LOW_SOFT), ("Medio", 46, 70, MED_SOFT), ("Alto", 71, 100, HIGH_SOFT)]
rb0 = rb + 1
for i, (b, mn, mx, col) in enumerate(bandas):
    rr = rb0 + i
    cb = ws.cell(row=rr, column=1, value=b); cb.font = bf(bold=True); cb.fill = fill(col); cb.border = BORDER
    cmn = ws.cell(row=rr, column=2, value=mn); cmn.font = input_font(); cmn.fill = fill(YELLOW_FILL); cmn.border = BORDER
    cmx = ws.cell(row=rr, column=3, value=mx); cmx.font = input_font(); cmx.fill = fill(YELLOW_FILL); cmx.border = BORDER
named(wb, "Banda_Bajo_Min", f"'00_Parametros'!$B${rb0}")
named(wb, "Banda_Bajo_Max", f"'00_Parametros'!$C${rb0}")
named(wb, "Banda_Medio_Min", f"'00_Parametros'!$B${rb0+1}")
named(wb, "Banda_Medio_Max", f"'00_Parametros'!$C${rb0+1}")
named(wb, "Banda_Alto_Min", f"'00_Parametros'!$B${rb0+2}")

print("Parametros: pesos y bandas OK, siguiente fila libre:", rb0 + len(bandas) + 2)

# --- Catalogo de indicadores (dropdowns con puntaje 1/3/5) -----------------
ric = rb0 + len(bandas) + 2
ws.cell(row=ric, column=1, value="Catalogo de Indicadores de Riesgo").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
ric += 1
ws.cell(row=ric, column=1, value="Factor"); ws.cell(row=ric, column=2, value="Indicador"); ws.cell(row=ric, column=3, value="Opcion (usada en los menus desplegables de 01_Expedientes)")
style_header_row(ws, ric, 1, 3, color=NAVY)
ric += 1

INDICADORES = [
    ("Cliente", "Tipo de persona", [
        "1 - Fisica, actividad simple",
        "3 - Moral con estructura ordinaria",
        "5 - Moral compleja, fideicomiso o estructura multinivel"]),
    ("Cliente", "Antiguedad de la relacion", [
        "1 - Mas de 3 anos, historial consistente",
        "3 - Entre 1 y 3 anos",
        "5 - Relacion nueva (menos de 1 ano) o sin historial verificable"]),
    ("Cliente", "Giro o actividad economica", [
        "1 - Bajo uso de efectivo, sector regulado",
        "3 - Uso moderado de efectivo",
        "5 - Sector intensivo en efectivo o de alta opacidad"]),
    ("Cliente", "Cooperacion en la KYC", [
        "1 - Documentacion completa y consistente",
        "3 - Documentacion incompleta subsanable",
        "5 - Reticencia, inconsistencias o negativa a identificar al beneficiario controlador"]),
    ("Producto", "Complejidad de la actividad vulnerable", [
        "1 - Operacion estandarizada, trazable",
        "3 - Complejidad media",
        "5 - Alta complejidad o posibilidad de anonimato"]),
    ("Producto", "Uso de efectivo", [
        "1 - Nulo o marginal",
        "3 - Moderado",
        "5 - Intensivo o preferente sobre otros medios de pago"]),
    ("Producto", "Uso de metales preciosos", [
        "1 - No aplica",
        "3 - Ocasional",
        "5 - Recurrente o en montos elevados"]),
    ("Producto", "Transparencia de la operacion", [
        "1 - Contraparte y proposito claros",
        "3 - Proposito parcialmente justificado",
        "5 - Estructuras interpuestas o terceros no identificados"]),
    ("Canal", "Modalidad de contacto", [
        "1 - Presencial, con entrevista directa",
        "3 - No presencial con verificacion digital reforzada",
        "5 - No presencial sin verificacion reforzada"]),
    ("Canal", "Intermediacion", [
        "1 - Trato directo con el cliente",
        "3 - A traves de representante identificado",
        "5 - A traves de gestor o tercero no identificado"]),
    ("Geografico", "Zona de domicilio u operacion", [
        "1 - Baja incidencia delictiva",
        "3 - Incidencia media",
        "5 - Zona de alta incidencia o fronteriza de alto riesgo"]),
    ("Geografico", "Jurisdiccion vinculada", [
        "1 - Sin vinculo con jurisdicciones senaladas",
        "3 - Vinculo indirecto",
        "5 - Jurisdiccion en listas de paises no cooperantes o de alto riesgo"]),
]

IND_RANGES = {}  # indicador -> (start_row, end_row)
for factor, indicador, opciones in INDICADORES:
    start = ric
    for opt in opciones:
        ws.cell(row=ric, column=1, value=factor).font = bf()
        ws.cell(row=ric, column=2, value=indicador).font = bf()
        c = ws.cell(row=ric, column=3, value=opt)
        c.font = input_font()
        for col in (1, 2, 3):
            ws.cell(row=ric, column=col).border = BORDER
        ric += 1
    IND_RANGES[indicador] = (start, ric - 1)

def rng(indicador):
    s, e = IND_RANGES[indicador]
    return f"'00_Parametros'!$C${s}:$C${e}"

named(wb, "List_TipoPersona", rng("Tipo de persona"))
named(wb, "List_Antiguedad", rng("Antiguedad de la relacion"))
named(wb, "List_Giro", rng("Giro o actividad economica"))
named(wb, "List_Cooperacion", rng("Cooperacion en la KYC"))
named(wb, "List_Complejidad", rng("Complejidad de la actividad vulnerable"))
named(wb, "List_UsoEfectivo", rng("Uso de efectivo"))
named(wb, "List_UsoMetales", rng("Uso de metales preciosos"))
named(wb, "List_Transparencia", rng("Transparencia de la operacion"))
named(wb, "List_Modalidad", rng("Modalidad de contacto"))
named(wb, "List_Intermediacion", rng("Intermediacion"))
named(wb, "List_ZonaDomicilio", rng("Zona de domicilio u operacion"))
named(wb, "List_Jurisdiccion", rng("Jurisdiccion vinculada"))

print("Catalogo de indicadores OK, siguiente fila libre:", ric + 1)

# --- Listas auxiliares (validacion de datos en otras hojas) ---------------
ral = ric + 2
ws.cell(row=ral, column=1, value="Listas Auxiliares (para menus desplegables)").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
ral += 1

def write_list(ws, row, col, header, values):
    ws.cell(row=row, column=col, value=header).font = bf(bold=True)
    ws.cell(row=row, column=col).fill = fill(LIGHT_GREY)
    for i, v in enumerate(values):
        c = ws.cell(row=row + 1 + i, column=col, value=v)
        c.font = input_font()
    return (row + 1, row + len(values))

s, e = write_list(ws, ral, 1, "Si/No", ["Si", "No"])
named(wb, "List_SiNo", f"'00_Parametros'!$A${s}:$A${e}")

s, e = write_list(ws, ral, 2, "Estatus de alerta", ["Pendiente", "En revision", "Desestimada", "Escalada", "Aviso generado"])
named(wb, "List_EstatusAlerta", f"'00_Parametros'!$B${s}:$B${e}")

s, e = write_list(ws, ral, 3, "Tipo de alerta", ["Riesgo Alto", "PEP", "Lista de interes", "Desviacion de perfil", "Exceso restriccion efectivo"])
named(wb, "List_TipoAlerta", f"'00_Parametros'!$C${s}:$C${e}")

s, e = write_list(ws, ral, 4, "Moneda", ["MXN", "USD", "EUR", "Otra"])
named(wb, "List_Moneda", f"'00_Parametros'!$D${s}:$D${e}")

s, e = write_list(ws, ral, 5, "Medio de pago", ["Efectivo", "Transferencia", "Cheque", "Tarjeta", "Otro"])
named(wb, "List_MedioPago", f"'00_Parametros'!$E${s}:$E${e}")

s, e = write_list(ws, ral, 6, "Tipo de acto (Art. 32)",
                   ["Inmuebles", "Vehiculos", "Metales preciosos, joyeria y obras de arte",
                    "Boletos de juegos y sorteos", "Blindaje", "Acciones o partes sociales",
                    "Arrendamiento", "Consignacion de pago"])
named(wb, "List_TipoActoArt32", f"'00_Parametros'!$F${s}:$F${e}")

s, e = write_list(ws, ral, 7, "Fraccion Art. 17 aplicable",
                   ["I", "II", "III", "IV", "V", "V Bis", "VI", "VII", "VIII", "IX", "X", "XIII", "XV", "XVI"])
named(wb, "List_FraccionArt17", f"'00_Parametros'!$G${s}:$G${e}")

rows_needed = max(2, 5, 5, 4, 5, 8, 14)
r_next = ral + 1 + rows_needed + 2
print("Listas auxiliares OK, siguiente fila libre:", r_next)

# --- Tabla de umbrales Art. 17 LFPIORPI (identificacion y aviso) ----------
rt = r_next
ws.cell(row=rt, column=1, value="Tabla de Umbrales - Art. 17 LFPIORPI (Identificacion y Aviso)").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
rt += 1
ws.cell(row=rt, column=1, value="Fraccion")
ws.cell(row=rt, column=2, value="Actividad")
ws.cell(row=rt, column=3, value="Identif. (UMA)")
ws.cell(row=rt, column=4, value="Identif. Siempre")
ws.cell(row=rt, column=5, value="Aviso (UMA)")
ws.cell(row=rt, column=6, value="Aviso Siempre")
style_header_row(ws, rt, 1, 6, color=NAVY)
rt += 1
ART17 = [
    ("I", "Juegos con apuesta, concursos y sorteos", 325, "No", 645, "No"),
    ("II", "Tarjetas de credito o de servicios", 805, "No", 1285, "No"),
    ("II", "Tarjetas prepagadas", 645, "No", 645, "No"),
    ("II", "Vales, cupones, monederos electronicos o certificados", 645, "No", 645, "No"),
    ("III", "Cheques de viajero", 0, "Si", 645, "No"),
    ("IV", "Prestamos o creditos, con o sin garantia", 0, "Si", 1605, "No"),
    ("V", "Comercializacion de bienes inmuebles", 0, "Si", 8025, "No"),
    ("V Bis", "Desarrollo inmobiliario", 0, "Si", 8025, "No"),
    ("VI", "Comercializacion de piedras y metales preciosos, joyas y relojes", 805, "No", 1605, "No"),
    ("VII", "Subasta y comercializacion de obras de arte", 2410, "No", 4815, "No"),
    ("VIII", "Distribucion y comercializacion de vehiculos", 3210, "No", 6420, "No"),
    ("IX", "Servicios de blindaje", 2410, "No", 4815, "No"),
    ("X", "Traslado y custodia de dinero o valores", 0, "Si", 3210, "No"),
    ("XIII", "Recepcion de donativos de organizaciones sin fines de lucro", 1605, "No", 3210, "No"),
    ("XV", "Derechos personales de uso y goce de bienes inmuebles", 1605, "No", 3210, "No"),
    ("XVI", "Operaciones con Activos Virtuales", 0, "Si", 210, "No"),
]
art17_start = rt
for frac, act, iuma, isiem, auma, asiem in ART17:
    ws.cell(row=rt, column=1, value=frac).font = bf(bold=True)
    ws.cell(row=rt, column=2, value=act).font = bf()
    ws.cell(row=rt, column=3, value=iuma).font = input_font()
    ws.cell(row=rt, column=4, value=isiem).font = input_font()
    ws.cell(row=rt, column=5, value=auma).font = input_font()
    ws.cell(row=rt, column=6, value=asiem).font = input_font()
    for col in range(1, 7):
        ws.cell(row=rt, column=col).border = BORDER
    rt += 1
art17_end = rt - 1
named(wb, "Tabla_Art17", f"'00_Parametros'!$A${art17_start}:$F${art17_end}")
ws.cell(row=rt, column=1, value="Fuente: sppld.sat.gob.mx/pld/interiores/umbrales.html - reforma DOF 16/07/2025.").font = bf(size=8, italic=True)
rt += 2

# --- Tabla de restriccion al efectivo - Art. 32 LFPIORPI -------------------
ws.cell(row=rt, column=1, value="Tabla de Restriccion al Uso de Efectivo y Metales - Art. 32 LFPIORPI").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
rt += 1
ws.cell(row=rt, column=1, value="Fraccion")
ws.cell(row=rt, column=2, value="Tipo de acto")
ws.cell(row=rt, column=3, value="Limite (UMA)")
style_header_row(ws, rt, 1, 3, color=NAVY)
rt += 1
ART32 = [
    ("I", "Inmuebles", 8025),
    ("II", "Vehiculos", 3210),
    ("III", "Metales preciosos, joyeria y obras de arte", 3210),
    ("IV", "Boletos de juegos y sorteos", 3210),
    ("V", "Blindaje", 3210),
    ("VI", "Acciones o partes sociales", 3210),
    ("VII", "Arrendamiento", 3210),
    ("VIII", "Consignacion de pago", 3210),
]
art32_start = rt
for frac, act, lim in ART32:
    ws.cell(row=rt, column=1, value=frac).font = bf(bold=True)
    ws.cell(row=rt, column=2, value=act).font = bf()
    ws.cell(row=rt, column=3, value=lim).font = input_font()
    for col in range(1, 4):
        ws.cell(row=rt, column=col).border = BORDER
    rt += 1
art32_end = rt - 1
named(wb, "Tabla_Art32", f"'00_Parametros'!$A${art32_start}:$C${art32_end}")
ws.cell(row=rt, column=1, value="Fuente: sppld.sat.gob.mx/pld/interiores/restriccion.html - reforma DOF 16/07/2025.").font = bf(size=8, italic=True)

# Single-cell shortcuts for fraccion VI (usados directo en 06_Efectivo_Metales)
frac_vi_row = [i for i, row in enumerate(ART17, start=art17_start) if row[0] == "VI"][0]
named(wb, "Umbral_Ident_FraccVI_UMA", f"'00_Parametros'!$C${frac_vi_row}")
named(wb, "Umbral_Aviso_FraccVI_UMA", f"'00_Parametros'!$E${frac_vi_row}")

ws.freeze_panes = "A3"
print("Tablas de umbrales OK. art17:", art17_start, art17_end, "art32:", art32_start, art32_end, "fraccVI row:", frac_vi_row)
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# SHEET 2: 01_Expedientes  (Modulo 1)
# ===========================================================================
ws = wb.create_sheet("01_Expedientes")
ws.sheet_properties.tabColor = NAVY
ws.sheet_view.showGridLines = False

EXP_HEADERS = [
    "ID Cliente", "Nombre / Razon Social", "Tipo de Persona", "RFC", "CURP",
    "Fecha de Alta", "Antiguedad de la Relacion", "Giro o Actividad Economica",
    "Cooperacion en la KYC", "Complejidad de la Actividad Vulnerable", "Uso de Efectivo",
    "Uso de Metales Preciosos", "Transparencia de la Operacion", "Modalidad de Contacto",
    "Intermediacion", "Zona de Domicilio u Operacion", "Jurisdiccion Vinculada",
    "PEP", "Beneficiario Controlador - Nombre", "Beneficiario Controlador - % Participacion",
    "Fraccion Art. 17 Aplicable", "Documentos Completos", "Fecha Vencimiento Documento",
    "Dias para Vencimiento", "Grado de Riesgo Vigente", "Proxima Revision", "Notas",
]
title_block(ws, "01 - Expedientes de Clientes", "Modulo 1 - Expediente unico por cliente. Columnas C, G-Q, R, U, V son menus desplegables.", color=NAVY, end_col="AA")
HEAD_ROW = 4
for i, h in enumerate(EXP_HEADERS, start=1):
    c = ws.cell(row=HEAD_ROW, column=i, value=h)
    c.font = hf(size=9)
    c.fill = fill(NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c.border = BORDER
ws.row_dimensions[HEAD_ROW].height = 32
ws.freeze_panes = ws.cell(row=HEAD_ROW + 1, column=4).coordinate

widths = {"A": 12, "B": 30, "C": 16, "D": 14, "E": 14, "F": 13, "G": 16, "H": 16, "I": 16,
          "J": 16, "K": 16, "L": 16, "M": 16, "N": 16, "O": 16, "P": 16, "Q": 16, "R": 8,
          "S": 24, "T": 12, "U": 12, "V": 10, "W": 14, "X": 10, "Y": 16, "Z": 14, "AA": 26}
set_col_widths(ws, widths)

LAST_ROW = 104  # 100 data rows
FIRST_DATA_ROW = HEAD_ROW + 1

EXAMPLES = [
    ["CLI-0001", "Constructora Ejemplo, S.A. de C.V.", "3 - Moral con estructura ordinaria", "CEJ850101AB1", "",
     datetime.date(2023, 3, 15), "3 - Entre 1 y 3 anos", "1 - Bajo uso de efectivo, sector regulado",
     "1 - Documentacion completa y consistente", "3 - Complejidad media", "1 - Nulo o marginal",
     "1 - No aplica", "1 - Contraparte y proposito claros", "1 - Presencial, con entrevista directa",
     "1 - Trato directo con el cliente", "1 - Baja incidencia delictiva", "1 - Sin vinculo con jurisdicciones senaladas",
     "No", "Roberto Ejemplo Diaz", 0.60, "V", "Si", datetime.date(2027, 3, 15), None, None, None,
     "EJEMPLO - borrar antes de usar en produccion"],
    ["CLI-0002", "Juan Perez Ejemplo", "1 - Fisica, actividad simple", "PEEJ800101XY2", "PEEJ800101HDFXXX01",
     datetime.date(2026, 6, 1), "5 - Relacion nueva (menos de 1 ano) o sin historial verificable", "5 - Sector intensivo en efectivo o de alta opacidad",
     "3 - Documentacion incompleta subsanable", "5 - Alta complejidad o posibilidad de anonimato", "5 - Intensivo o preferente sobre otros medios de pago",
     "5 - Recurrente o en montos elevados", "3 - Proposito parcialmente justificado", "3 - No presencial con verificacion digital reforzada",
     "1 - Trato directo con el cliente", "3 - Incidencia media", "1 - Sin vinculo con jurisdicciones senaladas",
     "No", "", None, "VI", "No", datetime.date(2026, 9, 30), None, None, None,
     "EJEMPLO - borrar antes de usar en produccion"],
]

for r_off, row_vals in enumerate(EXAMPLES):
    rr = FIRST_DATA_ROW + r_off
    for ci, val in enumerate(row_vals, start=1):
        cell = ws.cell(row=rr, column=ci)
        header = EXP_HEADERS[ci - 1]
        if header == "Grado de Riesgo Vigente":
            cell.value = f"=IFERROR(INDEX('03_Motor_Riesgo'!$H:$H,MATCH($A{rr},'03_Motor_Riesgo'!$A:$A,0)),\"\")"
            cell.font = bf()
        elif header == "Proxima Revision":
            cell.value = f"=IFERROR(INDEX('03_Motor_Riesgo'!$K:$K,MATCH($A{rr},'03_Motor_Riesgo'!$A:$A,0)),\"\")"
            cell.font = bf(); cell.number_format = "yyyy-mm-dd"
        elif header == "Dias para Vencimiento":
            cell.value = f"=W{rr}-TODAY()"
            cell.font = bf()
        else:
            cell.value = val
            cell.font = input_font() if val not in (None, "") else bf()
            if header in ("Fecha de Alta", "Fecha Vencimiento Documento"):
                cell.number_format = "yyyy-mm-dd"
            if header == "Beneficiario Controlador - % Participacion":
                cell.number_format = "0%"
        cell.border = BORDER

# extend formulas (Dias/Riesgo/Revision) down through all rows, blank input cells for the rest
for rr in range(FIRST_DATA_ROW, LAST_ROW + 1):
    ws.cell(row=rr, column=24, value=f"=IF(W{rr}=\"\",\"\",W{rr}-TODAY())").font = bf()  # X Dias venc
    ws.cell(row=rr, column=25, value=f"=IFERROR(INDEX('03_Motor_Riesgo'!$H:$H,MATCH($A{rr},'03_Motor_Riesgo'!$A:$A,0)),\"\")").font = bf()  # Y Riesgo
    cy = ws.cell(row=rr, column=26, value=f"=IFERROR(INDEX('03_Motor_Riesgo'!$K:$K,MATCH($A{rr},'03_Motor_Riesgo'!$A:$A,0)),\"\")")
    cy.font = bf(); cy.number_format = "yyyy-mm-dd"
    for col in range(1, 28):
        ws.cell(row=rr, column=col).border = BORDER

# Data validations (dropdowns)
add_list_dv(ws, "List_TipoPersona", f"C{FIRST_DATA_ROW}:C{LAST_ROW}")
add_list_dv(ws, "List_Antiguedad", f"G{FIRST_DATA_ROW}:G{LAST_ROW}")
add_list_dv(ws, "List_Giro", f"H{FIRST_DATA_ROW}:H{LAST_ROW}")
add_list_dv(ws, "List_Cooperacion", f"I{FIRST_DATA_ROW}:I{LAST_ROW}")
add_list_dv(ws, "List_Complejidad", f"J{FIRST_DATA_ROW}:J{LAST_ROW}")
add_list_dv(ws, "List_UsoEfectivo", f"K{FIRST_DATA_ROW}:K{LAST_ROW}")
add_list_dv(ws, "List_UsoMetales", f"L{FIRST_DATA_ROW}:L{LAST_ROW}")
add_list_dv(ws, "List_Transparencia", f"M{FIRST_DATA_ROW}:M{LAST_ROW}")
add_list_dv(ws, "List_Modalidad", f"N{FIRST_DATA_ROW}:N{LAST_ROW}")
add_list_dv(ws, "List_Intermediacion", f"O{FIRST_DATA_ROW}:O{LAST_ROW}")
add_list_dv(ws, "List_ZonaDomicilio", f"P{FIRST_DATA_ROW}:P{LAST_ROW}")
add_list_dv(ws, "List_Jurisdiccion", f"Q{FIRST_DATA_ROW}:Q{LAST_ROW}")
add_list_dv(ws, "List_SiNo", f"R{FIRST_DATA_ROW}:R{LAST_ROW}")
add_list_dv(ws, "List_FraccionArt17", f"U{FIRST_DATA_ROW}:U{LAST_ROW}")
add_list_dv(ws, "List_SiNo", f"V{FIRST_DATA_ROW}:V{LAST_ROW}")

ws.auto_filter.ref = f"A{HEAD_ROW}:AA{LAST_ROW}"

# Conditional formatting on risk column and vencimiento
ws.conditional_formatting.add(f"Y{FIRST_DATA_ROW}:Y{LAST_ROW}",
    FormulaRule(formula=[f'ISNUMBER(SEARCH("Alto",Y{FIRST_DATA_ROW}))'], fill=fill(HIGH_SOFT)))
ws.conditional_formatting.add(f"Y{FIRST_DATA_ROW}:Y{LAST_ROW}",
    FormulaRule(formula=[f'ISNUMBER(SEARCH("Medio",Y{FIRST_DATA_ROW}))'], fill=fill(MED_SOFT)))
ws.conditional_formatting.add(f"Y{FIRST_DATA_ROW}:Y{LAST_ROW}",
    FormulaRule(formula=[f'ISNUMBER(SEARCH("Bajo",Y{FIRST_DATA_ROW}))'], fill=fill(LOW_SOFT)))
ws.conditional_formatting.add(f"X{FIRST_DATA_ROW}:X{LAST_ROW}",
    CellIsRule(operator="lessThan", formula=["31"], fill=fill(HIGH_SOFT)))

print("01_Expedientes OK")
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# SHEET 3: 05_Listas_PEP  (Modulo 5 - insumo de depuracion)
# ===========================================================================
ws = wb.create_sheet("05_Listas_PEP")
ws.sheet_properties.tabColor = MED
ws.sheet_view.showGridLines = False
set_col_widths(ws, {"A": 30, "B": 22, "C": 16, "D": 22, "E": 14, "F": 20})
title_block(ws, "05 - Listas PEP y de Personas de Interes",
            "Modulo 5 - Insumo para la depuracion automatica del Motor de Riesgo. Actualiza estas listas periodicamente.",
            color=MED, end_col="F")

ws["A4"] = "Personas Politicamente Expuestas (PEP)"
ws["A4"].font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
pep_headers = ["Nombre Completo", "Cargo", "Pais", "Tipo (Nacional/Extranjero/Organismo Int.)", "Fecha de Registro", "Fuente"]
PEP_HEAD_ROW = 5
for i, h in enumerate(pep_headers, start=1):
    c = ws.cell(row=PEP_HEAD_ROW, column=i, value=h)
    c.font = hf(size=9); c.fill = fill(MED); c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BORDER
ws.row_dimensions[PEP_HEAD_ROW].height = 26
PEP_FIRST = PEP_HEAD_ROW + 1
PEP_LAST = PEP_FIRST + 49  # 50 rows
example_pep = ["Ejemplo Funcionario Publico", "Titular de Ejemplo", "Mexico", "Nacional", datetime.date(2026, 1, 15), "EJEMPLO - borrar"]
for ci, v in enumerate(example_pep, start=1):
    c = ws.cell(row=PEP_FIRST, column=ci, value=v)
    c.font = input_font()
    if ci == 5:
        c.number_format = "yyyy-mm-dd"
for rr in range(PEP_FIRST, PEP_LAST + 1):
    for ci in range(1, 7):
        ws.cell(row=rr, column=ci).border = BORDER
named(wb, "Lista_PEP_Nombres", f"'05_Listas_PEP'!$A${PEP_FIRST}:$A${PEP_LAST}")

BL_TITLE_ROW = PEP_LAST + 3
ws.cell(row=BL_TITLE_ROW, column=1, value="Personas de Interes / Listas de Personas Bloqueadas").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
BL_HEAD_ROW = BL_TITLE_ROW + 1
bl_headers = ["Nombre Completo", "Lista de Origen", "Fecha de Actualizacion", "Fuente"]
for i, h in enumerate(bl_headers, start=1):
    c = ws.cell(row=BL_HEAD_ROW, column=i, value=h)
    c.font = hf(size=9); c.fill = fill(MED); c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BORDER
ws.row_dimensions[BL_HEAD_ROW].height = 26
BL_FIRST = BL_HEAD_ROW + 1
BL_LAST = BL_FIRST + 49
example_bl = ["Ejemplo Persona Bloqueada", "OFAC", datetime.date(2026, 2, 1), "EJEMPLO - borrar"]
for ci, v in enumerate(example_bl, start=1):
    c = ws.cell(row=BL_FIRST, column=ci, value=v)
    c.font = input_font()
    if ci == 3:
        c.number_format = "yyyy-mm-dd"
for rr in range(BL_FIRST, BL_LAST + 1):
    for ci in range(1, 5):
        ws.cell(row=rr, column=ci).border = BORDER
named(wb, "Lista_Bloqueados_Nombres", f"'05_Listas_PEP'!$A${BL_FIRST}:$A${BL_LAST}")

dv_origen = DataValidation(type="list", formula1='"OFAC,ONU,Nacional - UIF,Otra"', allow_blank=True)
ws.add_data_validation(dv_origen)
dv_origen.add(f"B{BL_FIRST}:B{BL_LAST}")
dv_tipo_pep = DataValidation(type="list", formula1='"Nacional,Extranjero,Organismo Internacional"', allow_blank=True)
ws.add_data_validation(dv_tipo_pep)
dv_tipo_pep.add(f"D{PEP_FIRST}:D{PEP_LAST}")

ws.freeze_panes = "A6"
print("05_Listas_PEP OK. PEP:", PEP_FIRST, PEP_LAST, "Bloqueados:", BL_FIRST, BL_LAST)
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# SHEET 4: 06_Efectivo_Metales  (Modulo 6)
# ===========================================================================
ws = wb.create_sheet("06_Efectivo_Metales")
ws.sheet_properties.tabColor = LOW
ws.sheet_view.showGridLines = False

EM_HEADERS = ["ID Operacion", "ID Cliente", "Fecha", "Tipo de Acto (Art. 32)", "Pago en Efectivo o Metales",
              "Monto (MXN)", "Monto (UMA)", "Limite Art.32 (UMA)", "Limite Art.32 (MXN)",
              "Excede Restriccion de Efectivo", "Aplica Art.17 Fracc. VI (Metales)",
              "Requiere Identificacion (Fracc. VI)", "Requiere Aviso (Fracc. VI)",
              "Acumulado Mensual Cliente (UMA)", "Fraccionamiento Sospechoso"]
title_block(ws, "06 - Monitoreo de Efectivo y Metales Preciosos",
            "Modulo 6 - Aplica dos topes independientes: Art. 17 fracc. VI (identificacion/aviso) y Art. 32 (restriccion al pago en efectivo).",
            color=LOW, end_col="O")
EM_HEAD_ROW = 4
for i, h in enumerate(EM_HEADERS, start=1):
    c = ws.cell(row=EM_HEAD_ROW, column=i, value=h)
    c.font = hf(size=9); c.fill = fill(LOW); c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BORDER
ws.row_dimensions[EM_HEAD_ROW].height = 40
set_col_widths(ws, {"A": 12, "B": 12, "C": 12, "D": 22, "E": 14, "F": 14, "G": 12, "H": 12, "I": 14,
                     "J": 14, "K": 14, "L": 14, "M": 14, "N": 16, "O": 14})
EM_FIRST = EM_HEAD_ROW + 1
EM_LAST = EM_FIRST + 79  # 80 rows

EM_EXAMPLES = [
    ["OP-EM-0001", "CLI-0001", datetime.date(2026, 7, 10), "Metales preciosos, joyeria y obras de arte", "Si", 60000],
    ["OP-EM-0002", "CLI-0002", datetime.date(2026, 7, 15), "Metales preciosos, joyeria y obras de arte", "Si", 420000],
]
for r_off, (opid, cli, fecha, tipo, pago, monto) in enumerate(EM_EXAMPLES):
    rr = EM_FIRST + r_off
    ws.cell(row=rr, column=1, value=opid).font = input_font()
    ws.cell(row=rr, column=2, value=cli).font = input_font()
    cf = ws.cell(row=rr, column=3, value=fecha); cf.font = input_font(); cf.number_format = "yyyy-mm-dd"
    ws.cell(row=rr, column=4, value=tipo).font = input_font()
    ws.cell(row=rr, column=5, value=pago).font = input_font()
    cm = ws.cell(row=rr, column=6, value=monto); cm.font = input_font(); cm.number_format = '"$"#,##0.00'

for rr in range(EM_FIRST, EM_LAST + 1):
    g = ws.cell(row=rr, column=7, value=f"=IF(F{rr}=\"\",\"\",F{rr}/Valor_UMA)")
    g.font = bf(); g.number_format = "#,##0.0"
    h = ws.cell(row=rr, column=8, value=f"=IFERROR(INDEX(Tabla_Art32,MATCH(D{rr},INDEX(Tabla_Art32,0,2),0),3),\"\")")
    h.font = bf(); h.number_format = "#,##0"
    i_ = ws.cell(row=rr, column=9, value=f"=IF(H{rr}=\"\",\"\",H{rr}*Valor_UMA)")
    i_.font = bf(); i_.number_format = '"$"#,##0.00'
    j = ws.cell(row=rr, column=10, value=f"=IF(OR(F{rr}=\"\",H{rr}=\"\"),\"\",IF(AND(E{rr}=\"Si\",G{rr}>H{rr}),\"Si\",\"No\"))")
    j.font = bf()
    k = ws.cell(row=rr, column=11, value=f"=IF(D{rr}=\"Metales preciosos, joyeria y obras de arte\",\"Si\",\"No\")")
    k.font = bf()
    l = ws.cell(row=rr, column=12, value=f"=IF(G{rr}=\"\",\"\",IF(AND(K{rr}=\"Si\",G{rr}>=Umbral_Ident_FraccVI_UMA),\"Si\",\"No\"))")
    l.font = bf()
    m = ws.cell(row=rr, column=13, value=f"=IF(G{rr}=\"\",\"\",IF(AND(K{rr}=\"Si\",G{rr}>=Umbral_Aviso_FraccVI_UMA),\"Si\",\"No\"))")
    m.font = bf()
    n = ws.cell(row=rr, column=14,
        value=(f"=IF(B{rr}=\"\",\"\",SUMPRODUCT(($B${EM_FIRST}:$B${EM_LAST}=B{rr})*($K${EM_FIRST}:$K${EM_LAST}=\"Si\")*"
               f"(YEAR($C${EM_FIRST}:$C${EM_LAST})=YEAR(C{rr}))*(MONTH($C${EM_FIRST}:$C${EM_LAST})=MONTH(C{rr}))*($F${EM_FIRST}:$F${EM_LAST}/Valor_UMA)))"))
    n.font = bf(); n.number_format = "#,##0.0"
    o = ws.cell(row=rr, column=15, value=f"=IF(N{rr}=\"\",\"\",IF(AND(N{rr}>=Umbral_Aviso_FraccVI_UMA,G{rr}<Umbral_Aviso_FraccVI_UMA),\"Revisar\",\"\"))")
    o.font = bf()
    for col in range(1, 16):
        ws.cell(row=rr, column=col).border = BORDER

add_list_dv(ws, "List_TipoActoArt32", f"D{EM_FIRST}:D{EM_LAST}")
add_list_dv(ws, "List_SiNo", f"E{EM_FIRST}:E{EM_LAST}")

ws.conditional_formatting.add(f"J{EM_FIRST}:J{EM_LAST}",
    FormulaRule(formula=[f'J{EM_FIRST}="Si"'], fill=fill(HIGH_SOFT)))
ws.conditional_formatting.add(f"M{EM_FIRST}:M{EM_LAST}",
    FormulaRule(formula=[f'M{EM_FIRST}="Si"'], fill=fill(MED_SOFT)))
ws.conditional_formatting.add(f"O{EM_FIRST}:O{EM_LAST}",
    FormulaRule(formula=[f'O{EM_FIRST}="Revisar"'], fill=fill(HIGH_SOFT)))

ws.auto_filter.ref = f"A{EM_HEAD_ROW}:O{EM_LAST}"
ws.freeze_panes = ws.cell(row=EM_FIRST, column=4).coordinate

print("06_Efectivo_Metales OK", EM_FIRST, EM_LAST)
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# SHEET 5: 03_Motor_Riesgo  (Modulo 4)
# ===========================================================================
ws = wb.create_sheet("03_Motor_Riesgo")
ws.sheet_properties.tabColor = OXBLOOD
ws.sheet_view.showGridLines = False

MR_HEADERS = ["ID Cliente", "Nombre", "Prom. Cliente (1-5)", "Prom. Producto (1-5)", "Prom. Canal (1-5)",
              "Prom. Geografico (1-5)", "Puntaje Ponderado (0-100)", "Banda Final", "PEP", "Coincidencia Lista",
              "Proxima Revision", "Efectivo/Metales sobre Limite", "Geografia Alta", "Banda Base (sin Override)",
              "Motivo del Override", "Fecha de Calificacion"]
title_block(ws, "03 - Motor de Ejecucion de la Metodologia (Scoring)",
            "Modulo 4 - Recalcula solo; no editar columnas negras. Columna P (Fecha de Calificacion) se actualiza manualmente en cada recalificacion.",
            color=OXBLOOD, end_col="P")
MR_HEAD_ROW = 4
for i, h in enumerate(MR_HEADERS, start=1):
    c = ws.cell(row=MR_HEAD_ROW, column=i, value=h)
    c.font = hf(size=9); c.fill = fill(OXBLOOD); c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BORDER
ws.row_dimensions[MR_HEAD_ROW].height = 36
set_col_widths(ws, {"A": 12, "B": 30, "C": 13, "D": 13, "E": 13, "F": 13, "G": 15, "H": 12, "I": 8,
                     "J": 13, "K": 14, "L": 16, "M": 12, "N": 15, "O": 26, "P": 14})
MR_FIRST = MR_HEAD_ROW + 1
MR_LAST = MR_FIRST + (LAST_ROW - FIRST_DATA_ROW)  # mirror Expedientes row count

for off in range(0, MR_LAST - MR_FIRST + 1):
    rr = MR_FIRST + off
    exp_rr = FIRST_DATA_ROW + off

    ws.cell(row=rr, column=1, value=f"='01_Expedientes'!A{exp_rr}").font = bf()
    ws.cell(row=rr, column=2, value=f"='01_Expedientes'!B{exp_rr}").font = bf()

    c_cli = ws.cell(row=rr, column=3, value=(
        f"=IFERROR((VALUE(LEFT('01_Expedientes'!C{exp_rr},1))+VALUE(LEFT('01_Expedientes'!G{exp_rr},1))"
        f"+VALUE(LEFT('01_Expedientes'!H{exp_rr},1))+VALUE(LEFT('01_Expedientes'!I{exp_rr},1)))/4,\"\")"))
    c_cli.font = bf(); c_cli.number_format = "0.0"

    c_pro = ws.cell(row=rr, column=4, value=(
        f"=IFERROR((VALUE(LEFT('01_Expedientes'!J{exp_rr},1))+VALUE(LEFT('01_Expedientes'!K{exp_rr},1))"
        f"+VALUE(LEFT('01_Expedientes'!L{exp_rr},1))+VALUE(LEFT('01_Expedientes'!M{exp_rr},1)))/4,\"\")"))
    c_pro.font = bf(); c_pro.number_format = "0.0"

    c_can = ws.cell(row=rr, column=5, value=(
        f"=IFERROR((VALUE(LEFT('01_Expedientes'!N{exp_rr},1))+VALUE(LEFT('01_Expedientes'!O{exp_rr},1)))/2,\"\")"))
    c_can.font = bf(); c_can.number_format = "0.0"

    c_geo = ws.cell(row=rr, column=6, value=(
        f"=IFERROR((VALUE(LEFT('01_Expedientes'!P{exp_rr},1))+VALUE(LEFT('01_Expedientes'!Q{exp_rr},1)))/2,\"\")"))
    c_geo.font = bf(); c_geo.number_format = "0.0"

    c_pun = ws.cell(row=rr, column=7, value=(
        f"=IF(OR(C{rr}=\"\",D{rr}=\"\",E{rr}=\"\",F{rr}=\"\"),\"\","
        f"(C{rr}-1)/4*Peso_Cliente*100+(D{rr}-1)/4*Peso_Producto*100+(E{rr}-1)/4*Peso_Canal*100+(F{rr}-1)/4*Peso_Geografico*100)"))
    c_pun.font = bf(); c_pun.number_format = "0.0"

    c_i = ws.cell(row=rr, column=9, value=(
        f"=IF(OR('01_Expedientes'!R{exp_rr}=\"Si\",COUNTIF(Lista_PEP_Nombres,B{rr})>0),\"Si\",\"No\")"))
    c_i.font = bf()

    c_j = ws.cell(row=rr, column=10, value=f"=IF(COUNTIF(Lista_Bloqueados_Nombres,B{rr})>0,\"Si\",\"No\")")
    c_j.font = bf()

    c_l = ws.cell(row=rr, column=12, value=(
        f"=IF(COUNTIFS('06_Efectivo_Metales'!$B:$B,A{rr},'06_Efectivo_Metales'!$J:$J,\"Si\")>0,\"Si\","
        f"IF(COUNTIFS('06_Efectivo_Metales'!$B:$B,A{rr},'06_Efectivo_Metales'!$M:$M,\"Si\")>0,\"Si\",\"No\"))"))
    c_l.font = bf()

    c_m = ws.cell(row=rr, column=13, value=(
        f"=IFERROR(IF(OR(VALUE(LEFT('01_Expedientes'!P{exp_rr},1))=5,VALUE(LEFT('01_Expedientes'!Q{exp_rr},1))=5),\"Si\",\"No\"),\"No\")"))
    c_m.font = bf()

    c_n = ws.cell(row=rr, column=14, value=(
        f"=IF(G{rr}=\"\",\"\",IF(G{rr}>=Banda_Alto_Min,\"Alto\",IF(G{rr}>=Banda_Medio_Min,\"Medio\",\"Bajo\")))"))
    c_n.font = bf()

    c_o = ws.cell(row=rr, column=15, value=(
        f"=IF(N{rr}=\"\",\"\",TRIM(IF(I{rr}=\"Si\",\"PEP \",\"\")&IF(J{rr}=\"Si\",\"Lista \",\"\")"
        f"&IF(L{rr}=\"Si\",\"Efectivo/Metales \",\"\")&IF(M{rr}=\"Si\",\"Geografia \",\"\")))"))
    c_o.font = bf()

    c_h = ws.cell(row=rr, column=8, value=(
        f"=IF(N{rr}=\"\",\"\",IF(OR(I{rr}=\"Si\",J{rr}=\"Si\",L{rr}=\"Si\",M{rr}=\"Si\"),\"Alto\",N{rr}))"))
    c_h.font = bf(bold=True)

    if off < 2:
        c_p = ws.cell(row=rr, column=16, value=datetime.date(2026, 8, 1))
        c_p.font = input_font()
    else:
        c_p = ws.cell(row=rr, column=16, value=None)
        c_p.font = input_font()
    c_p.number_format = "yyyy-mm-dd"

    c_k = ws.cell(row=rr, column=11, value=(
        f"=IF(OR(H{rr}=\"\",P{rr}=\"\"),\"\",IF(H{rr}=\"Alto\",P{rr}+365,IF(H{rr}=\"Medio\",EDATE(P{rr},24),EDATE(P{rr},36))))"))
    c_k.font = bf(); c_k.number_format = "yyyy-mm-dd"

    for col in range(1, 17):
        ws.cell(row=rr, column=col).border = BORDER

ws.conditional_formatting.add(f"H{MR_FIRST}:H{MR_LAST}", FormulaRule(formula=[f'H{MR_FIRST}="Alto"'], fill=fill(HIGH_SOFT)))
ws.conditional_formatting.add(f"H{MR_FIRST}:H{MR_LAST}", FormulaRule(formula=[f'H{MR_FIRST}="Medio"'], fill=fill(MED_SOFT)))
ws.conditional_formatting.add(f"H{MR_FIRST}:H{MR_LAST}", FormulaRule(formula=[f'H{MR_FIRST}="Bajo"'], fill=fill(LOW_SOFT)))

ws.auto_filter.ref = f"A{MR_HEAD_ROW}:P{MR_LAST}"
ws.freeze_panes = ws.cell(row=MR_FIRST, column=3).coordinate

print("03_Motor_Riesgo OK", MR_FIRST, MR_LAST)
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# SHEET 6: 02_Perfil_Operaciones  (Modulo 2)
# ===========================================================================
ws = wb.create_sheet("02_Perfil_Operaciones")
ws.sheet_properties.tabColor = "2F6B7A"
ws.sheet_view.showGridLines = False
title_block(ws, "02 - Perfil Transaccional y Bitacora de Operaciones",
            "Modulo 2 - Tabla A: perfil esperado por cliente. Tabla B: bitacora de operaciones con deteccion de desviacion.",
            color="2F6B7A", end_col="M")

# --- Tabla A: Perfil esperado ---------------------------------------------
ws.cell(row=4, column=1, value="Tabla A - Perfil Transaccional Esperado por Cliente").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
TA_HEAD_ROW = 5
TA_HEADERS = ["ID Cliente", "Nombre", "Fraccion Art.17 Aplicable", "Monto Esperado Min (MXN)",
              "Monto Esperado Max (MXN)", "Frecuencia Esperada (op./mes)", "Tipo de Operacion Habitual",
              "Fecha Ultima Actualizacion"]
for i, h in enumerate(TA_HEADERS, start=1):
    c = ws.cell(row=TA_HEAD_ROW, column=i, value=h)
    c.font = hf(size=9); c.fill = fill("2F6B7A"); c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BORDER
ws.row_dimensions[TA_HEAD_ROW].height = 30
set_col_widths(ws, {"A": 12, "B": 30, "C": 14, "D": 16, "E": 16, "F": 16, "G": 22, "H": 15,
                     "I": 2, "J": 12, "K": 12, "L": 16, "M": 16})
TA_FIRST = TA_HEAD_ROW + 1
TA_LAST = TA_FIRST + (LAST_ROW - FIRST_DATA_ROW)

TA_EXAMPLES = {
    "CLI-0001": (500000, 3000000, 2, "Venta de vivienda / lote"),
    "CLI-0002": (10000, 80000, 4, "Compra de joyeria al menudeo"),
}
for off in range(0, TA_LAST - TA_FIRST + 1):
    rr = TA_FIRST + off
    exp_rr = FIRST_DATA_ROW + off
    ws.cell(row=rr, column=1, value=f"='01_Expedientes'!A{exp_rr}").font = bf()
    ws.cell(row=rr, column=2, value=f"='01_Expedientes'!B{exp_rr}").font = bf()
    ws.cell(row=rr, column=3, value=f"='01_Expedientes'!U{exp_rr}").font = bf()
    cli_id = EXAMPLES[off][0] if off < len(EXAMPLES) else None
    if cli_id in TA_EXAMPLES:
        mn, mx, freq, tipo = TA_EXAMPLES[cli_id]
        ws.cell(row=rr, column=4, value=mn).font = input_font()
        ws.cell(row=rr, column=5, value=mx).font = input_font()
        ws.cell(row=rr, column=6, value=freq).font = input_font()
        ws.cell(row=rr, column=7, value=tipo).font = input_font()
        cdt = ws.cell(row=rr, column=8, value=datetime.date(2026, 8, 1)); cdt.font = input_font(); cdt.number_format = "yyyy-mm-dd"
    for col in (4, 5):
        ws.cell(row=rr, column=col).number_format = '"$"#,##0'
    for col in range(1, 9):
        ws.cell(row=rr, column=col).border = BORDER

# --- Tabla B: Bitacora de operaciones --------------------------------------
TB_TITLE_ROW = TA_LAST + 3
ws.cell(row=TB_TITLE_ROW, column=1, value="Tabla B - Bitacora de Operaciones").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
TB_HEAD_ROW = TB_TITLE_ROW + 1
TB_HEADERS = ["ID Operacion", "ID Cliente", "Fecha", "Monto (MXN)", "Moneda", "Tipo de Operacion",
              "Medio de Pago", "Contraparte", "Fraccion Art.17 Aplicable", "Fuera de Perfil",
              "Acumulado Mensual Cliente (UMA)", "Umbral de Aviso Aplicable (UMA)", "Requiere Aviso por Acumulado"]
for i, h in enumerate(TB_HEADERS, start=1):
    c = ws.cell(row=TB_HEAD_ROW, column=i, value=h)
    c.font = hf(size=9); c.fill = fill("2F6B7A"); c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BORDER
ws.row_dimensions[TB_HEAD_ROW].height = 34
TB_FIRST = TB_HEAD_ROW + 1
TB_LAST = TB_FIRST + 99

TB_EXAMPLES = [
    ("OP-0001", "CLI-0001", datetime.date(2026, 7, 5), 2500000, "MXN", "Venta de lote", "Transferencia", "Inmobiliaria Ejemplo S.A."),
    ("OP-0002", "CLI-0001", datetime.date(2026, 7, 20), 9000000, "MXN", "Venta de lote", "Transferencia", "Comprador Ejemplo Uno"),
    ("OP-0003", "CLI-0002", datetime.date(2026, 7, 8), 350000, "MXN", "Compra de joyeria", "Efectivo", "Cliente mostrador"),
]
for r_off, (opid, cli, fecha, monto, mon, tipo, medio, cpart) in enumerate(TB_EXAMPLES):
    rr = TB_FIRST + r_off
    ws.cell(row=rr, column=1, value=opid).font = input_font()
    ws.cell(row=rr, column=2, value=cli).font = input_font()
    cf = ws.cell(row=rr, column=3, value=fecha); cf.font = input_font(); cf.number_format = "yyyy-mm-dd"
    cm = ws.cell(row=rr, column=4, value=monto); cm.font = input_font(); cm.number_format = '"$"#,##0'
    ws.cell(row=rr, column=5, value=mon).font = input_font()
    ws.cell(row=rr, column=6, value=tipo).font = input_font()
    ws.cell(row=rr, column=7, value=medio).font = input_font()
    ws.cell(row=rr, column=8, value=cpart).font = input_font()

for rr in range(TB_FIRST, TB_LAST + 1):
    ci = ws.cell(row=rr, column=9, value=(
        f"=IFERROR(INDEX('01_Expedientes'!$U:$U,MATCH(B{rr},'01_Expedientes'!$A:$A,0)),\"\")"))
    ci.font = bf()
    cj = ws.cell(row=rr, column=10, value=(
        f"=IF(OR(B{rr}=\"\",D{rr}=\"\"),\"\",IFERROR(IF(OR(D{rr}<INDEX($D${TA_FIRST}:$D${TA_LAST},MATCH(B{rr},$A${TA_FIRST}:$A${TA_LAST},0)),"
        f"D{rr}>INDEX($E${TA_FIRST}:$E${TA_LAST},MATCH(B{rr},$A${TA_FIRST}:$A${TA_LAST},0))),\"Si\",\"No\"),\"Sin perfil\"))"))
    cj.font = bf()
    ck = ws.cell(row=rr, column=11, value=(
        f"=IF(B{rr}=\"\",\"\",SUMPRODUCT(($B${TB_FIRST}:$B${TB_LAST}=B{rr})*"
        f"(YEAR($C${TB_FIRST}:$C${TB_LAST})=YEAR(C{rr}))*(MONTH($C${TB_FIRST}:$C${TB_LAST})=MONTH(C{rr}))*"
        f"($D${TB_FIRST}:$D${TB_LAST}/Valor_UMA)))"))
    ck.font = bf(); ck.number_format = "#,##0.0"
    cl = ws.cell(row=rr, column=12, value=(
        f"=IF(I{rr}=\"\",\"\",IFERROR(INDEX(Tabla_Art17,MATCH(I{rr},INDEX(Tabla_Art17,0,1),0),5),\"\"))"))
    cl.font = bf(); cl.number_format = "#,##0"
    cmm = ws.cell(row=rr, column=13, value=(
        f"=IF(OR(K{rr}=\"\",L{rr}=\"\"),\"\",IF(K{rr}>=L{rr},\"Si\",\"No\"))"))
    cmm.font = bf()
    for col in range(1, 14):
        ws.cell(row=rr, column=col).border = BORDER

add_list_dv(ws, "List_Moneda", f"E{TB_FIRST}:E{TB_LAST}")
add_list_dv(ws, "List_MedioPago", f"G{TB_FIRST}:G{TB_LAST}")

ws.conditional_formatting.add(f"J{TB_FIRST}:J{TB_LAST}", FormulaRule(formula=[f'J{TB_FIRST}="Si"'], fill=fill(HIGH_SOFT)))
ws.conditional_formatting.add(f"M{TB_FIRST}:M{TB_LAST}", FormulaRule(formula=[f'M{TB_FIRST}="Si"'], fill=fill(MED_SOFT)))

ws.auto_filter.ref = f"A{TB_HEAD_ROW}:M{TB_LAST}"
ws.freeze_panes = ws.cell(row=TA_FIRST, column=3).coordinate

print("02_Perfil_Operaciones OK. TablaA:", TA_FIRST, TA_LAST, "TablaB:", TB_FIRST, TB_LAST)
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# SHEET 7: 04_Alertas  (Modulo 5)
# ===========================================================================
ws = wb.create_sheet("04_Alertas")
ws.sheet_properties.tabColor = HIGH
ws.sheet_view.showGridLines = False
title_block(ws, "04 - Bandeja de Alertas", "Modulo 5 - Riesgo Alto, PEP, listas de interes, desviacion de perfil y exceso de efectivo. Da seguimiento hasta cerrar cada alerta.",
            color=HIGH, end_col="J")

AL_HEADERS = ["ID Alerta", "Fecha de Deteccion", "ID Cliente", "Nombre", "Tipo de Alerta", "Detalle",
              "Estatus", "Responsable", "Justificacion de Resolucion", "Fecha de Resolucion"]
AL_HEAD_ROW = 4
for i, h in enumerate(AL_HEADERS, start=1):
    c = ws.cell(row=AL_HEAD_ROW, column=i, value=h)
    c.font = hf(size=9); c.fill = fill(HIGH); c.alignment = Alignment(wrap_text=True, vertical="center"); c.border = BORDER
ws.row_dimensions[AL_HEAD_ROW].height = 30
set_col_widths(ws, {"A": 12, "B": 13, "C": 12, "D": 28, "E": 20, "F": 32, "G": 16, "H": 16, "I": 34, "J": 14})
AL_FIRST = AL_HEAD_ROW + 1
AL_LAST = AL_FIRST + 99

AL_EXAMPLES = [
    ("AL-0001", datetime.date(2026, 7, 21), "CLI-0001", "Constructora Ejemplo, S.A. de C.V.", "Desviacion de perfil",
     "Operacion OP-0002 por $9,000,000 supera el monto maximo esperado del perfil ($3,000,000).", "Pendiente", "", "", None),
    ("AL-0002", datetime.date(2026, 7, 16), "CLI-0002", "Juan Perez Ejemplo", "Exceso restriccion efectivo",
     "Operacion OP-EM-0002 por $420,000 en efectivo excede el limite del Art. 32 (3,210 UMA) para metales/joyeria.", "En revision", "Analista Ejemplo", "", None),
]
for r_off, (aid, fecha, cli, nom, tipo, det, est, resp, just, fres) in enumerate(AL_EXAMPLES):
    rr = AL_FIRST + r_off
    ws.cell(row=rr, column=1, value=aid).font = input_font()
    cf = ws.cell(row=rr, column=2, value=fecha); cf.font = input_font(); cf.number_format = "yyyy-mm-dd"
    ws.cell(row=rr, column=3, value=cli).font = input_font()
    ws.cell(row=rr, column=4, value=nom).font = input_font()
    ws.cell(row=rr, column=5, value=tipo).font = input_font()
    ws.cell(row=rr, column=6, value=det).font = input_font()
    ws.cell(row=rr, column=6).alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(row=rr, column=7, value=est).font = input_font()
    ws.cell(row=rr, column=8, value=resp).font = input_font()
    ws.cell(row=rr, column=9, value=just).font = input_font()
    cfr = ws.cell(row=rr, column=10, value=fres); cfr.font = input_font(); cfr.number_format = "yyyy-mm-dd"
    ws.row_dimensions[rr].height = 30

for rr in range(AL_FIRST, AL_LAST + 1):
    for col in range(1, 11):
        ws.cell(row=rr, column=col).border = BORDER

add_list_dv(ws, "List_TipoAlerta", f"E{AL_FIRST}:E{AL_LAST}")
add_list_dv(ws, "List_EstatusAlerta", f"G{AL_FIRST}:G{AL_LAST}")

ws.conditional_formatting.add(f"G{AL_FIRST}:G{AL_LAST}", FormulaRule(formula=[f'G{AL_FIRST}="Pendiente"'], fill=fill(HIGH_SOFT)))
ws.conditional_formatting.add(f"G{AL_FIRST}:G{AL_LAST}", FormulaRule(formula=[f'G{AL_FIRST}="En revision"'], fill=fill(MED_SOFT)))
ws.conditional_formatting.add(f"G{AL_FIRST}:G{AL_LAST}", FormulaRule(formula=[f'G{AL_FIRST}="Aviso generado"'], fill=fill(LOW_SOFT)))

ws.auto_filter.ref = f"A{AL_HEAD_ROW}:J{AL_LAST}"
ws.freeze_panes = ws.cell(row=AL_FIRST, column=4).coordinate

print("04_Alertas OK", AL_FIRST, AL_LAST)
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# SHEET 8: 07_Dashboard
# ===========================================================================
ws = wb.create_sheet("07_Dashboard")
ws.sheet_properties.tabColor = NAVY
ws.sheet_view.showGridLines = False
set_col_widths(ws, {"A": 3, "B": 32, "C": 16, "D": 6, "E": 32, "F": 16})
title_block(ws, "07 - Tablero de Control", "Resumen en vivo de los seis modulos. Se recalcula solo a partir de las demas hojas.", color=NAVY, end_col="F")

def kpi_block(ws, row, col, label, formula, fmt=None, fill_color=LIGHT_GREY):
    c1 = ws.cell(row=row, column=col, value=label)
    c1.font = bf(size=9, bold=True); c1.fill = fill(fill_color); c1.border = BORDER
    c1.alignment = Alignment(wrap_text=True, vertical="center")
    c2 = ws.cell(row=row, column=col + 1, value=formula)
    c2.font = Font(name=FONT_NAME, size=14, bold=True, color=OXBLOOD)
    c2.fill = fill(fill_color); c2.border = BORDER
    c2.alignment = Alignment(horizontal="center", vertical="center")
    if fmt:
        c2.number_format = fmt
    ws.row_dimensions[row].height = 30

r = 4
ws.cell(row=r, column=2, value="Clientes por Grado de Riesgo").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
r += 1
kpi_block(ws, r, 2, "Clientes con expediente", f"=COUNTIF('01_Expedientes'!A{FIRST_DATA_ROW}:A{LAST_ROW},\"<>\")", fill_color=LIGHT_GREY); r += 1
kpi_block(ws, r, 2, "Riesgo Bajo", f"=COUNTIF('03_Motor_Riesgo'!H{MR_FIRST}:H{MR_LAST},\"Bajo\")", fill_color=LOW_SOFT); r += 1
kpi_block(ws, r, 2, "Riesgo Medio", f"=COUNTIF('03_Motor_Riesgo'!H{MR_FIRST}:H{MR_LAST},\"Medio\")", fill_color=MED_SOFT); r += 1
kpi_block(ws, r, 2, "Riesgo Alto", f"=COUNTIF('03_Motor_Riesgo'!H{MR_FIRST}:H{MR_LAST},\"Alto\")", fill_color=HIGH_SOFT); r += 1
kpi_block(ws, r, 2, "Clientes PEP", f"=COUNTIF('03_Motor_Riesgo'!I{MR_FIRST}:I{MR_LAST},\"Si\")", fill_color=HIGH_SOFT); r += 1
kpi_block(ws, r, 2, "Coincidencias con listas de interes", f"=COUNTIF('03_Motor_Riesgo'!J{MR_FIRST}:J{MR_LAST},\"Si\")", fill_color=HIGH_SOFT)

r2 = 4
ws.cell(row=r2, column=5, value="Alertas y Documentacion").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
r2 += 1
kpi_block(ws, r2, 5, "Alertas pendientes", f"=COUNTIF('04_Alertas'!G{AL_FIRST}:G{AL_LAST},\"Pendiente\")", fill_color=HIGH_SOFT); r2 += 1
kpi_block(ws, r2, 5, "Alertas en revision", f"=COUNTIF('04_Alertas'!G{AL_FIRST}:G{AL_LAST},\"En revision\")", fill_color=MED_SOFT); r2 += 1
kpi_block(ws, r2, 5, "Alertas cerradas (aviso generado)", f"=COUNTIF('04_Alertas'!G{AL_FIRST}:G{AL_LAST},\"Aviso generado\")", fill_color=LOW_SOFT); r2 += 1
kpi_block(ws, r2, 5, "Documentos por vencer (30 dias)", f"=COUNTIFS('01_Expedientes'!X{FIRST_DATA_ROW}:X{LAST_ROW},\"<=30\",'01_Expedientes'!X{FIRST_DATA_ROW}:X{LAST_ROW},\">=0\")", fill_color=HIGH_SOFT); r2 += 1
kpi_block(ws, r2, 5, "Documentos vencidos", f"=COUNTIF('01_Expedientes'!X{FIRST_DATA_ROW}:X{LAST_ROW},\"<0\")", fill_color=HIGH_SOFT); r2 += 1
kpi_block(ws, r2, 5, "Operaciones que exceden limite de efectivo", f"=COUNTIF('06_Efectivo_Metales'!J{EM_FIRST}:J{EM_LAST},\"Si\")", fill_color=HIGH_SOFT)

r3 = max(r, r2) + 3
ws.cell(row=r3, column=2, value="Revisiones de Riesgo Proximas (30 dias)").font = Font(name=FONT_NAME, bold=True, color=OXBLOOD)
r3 += 1
kpi_block(ws, r3, 2, "Clientes con revision en los proximos 30 dias",
          f"=COUNTIFS('03_Motor_Riesgo'!K{MR_FIRST}:K{MR_LAST},\">=\"&TODAY(),'03_Motor_Riesgo'!K{MR_FIRST}:K{MR_LAST},\"<=\"&(TODAY()+30))",
          fill_color=MED_SOFT)

ws.freeze_panes = "A3"
print("07_Dashboard OK")
wb.save("PLD_FT_Fase1.xlsx")

# ===========================================================================
# Reorder tabs to logical order and set active sheet
# ===========================================================================
order = ["Portada", "00_Parametros", "01_Expedientes", "02_Perfil_Operaciones", "03_Motor_Riesgo",
         "04_Alertas", "05_Listas_PEP", "06_Efectivo_Metales", "07_Dashboard"]
wb._sheets = [wb[name] for name in order]
wb.active = 0
wb.save("PLD_FT_Fase1.xlsx")
print("Workbook reordered and saved. Sheets:", wb.sheetnames)
