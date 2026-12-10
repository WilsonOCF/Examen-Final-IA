# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from content import *
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = os.path.join(os.path.dirname(__file__), "..", "entregables", "Cartera_IA_Camposol_Equipo2.docx")
FONT = "Times New Roman"
GREEN = "1B5E20"
SHADE = "C8E6C9"

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, m, Cm(2.5))
sec.different_first_page_header_footer = True

def set_font(run, size=11, bold=False, italic=False, color=None):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size); run.bold = bold; run.italic = italic
    if color: run.font.color.rgb = RGBColor.from_string(color)

st = doc.styles["Normal"]
st.font.name = FONT; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
pf = st.paragraph_format
pf.line_spacing = 1.5; pf.space_after = Pt(3); pf.space_before = Pt(0)

def para(text="", size=11, bold=False, italic=False, align=None, after=3, before=0, spacing=1.5, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.line_spacing = spacing
    if align == "c": p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "j": p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if text:
        set_font(p.add_run(text), size, bold, italic, color)
    return p

def rich(parts, align="j", after=3):
    """parts: list of (texto, negrita)"""
    p = para(align=align, after=after)
    for t, b in parts:
        set_font(p.add_run(t), 11, b)
    return p

def h1(t): para(t, 11, True, before=6, after=3, color=GREEN)
def h2(t): para(t, 11, True, before=3, after=2)

def bullet(text, boldlead=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.line_spacing = 1.5; p.paragraph_format.space_after = Pt(1)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if boldlead: set_font(p.add_run(boldlead), 11, True)
    set_font(p.add_run(text), 11)

def shade(cell, color):
    tcPr = cell._element.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), color)
    tcPr.append(sh)

def table(headers, rows, widths=None, size=9.5, center_cols=(), caption=None):
    if caption:
        para(caption, 10, True, italic=False, after=1, before=2, spacing=1.0)
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = ""
        p = c.paragraphs[0]; p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(0)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(p.add_run(h), size, True); shade(c, SHADE)
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r):
            cells[i].text = ""
            p = cells[i].paragraphs[0]; p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(0)
            if i in center_cols: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            bold = isinstance(v, tuple)
            set_font(p.add_run(v[0] if bold else str(v)), size, bold)
    if widths:
        t.autofit = False
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    para("", after=2, spacing=1.0)
    return t

def page_number_footer():
    p = sec.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(); set_font(r, 10)
    for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), tag)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
        r._element.append(e)

page_number_footer()

# ---------------- CARÁTULA ----------------
def rule(p, color="1B5E20", sz=12):
    pPr = p._p.get_or_add_pPr(); bd = OxmlElement("w:pBdr"); b = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", str(sz)), ("space", "6"), ("color", color)): b.set(qn("w:" + k), v)
    bd.append(b); pPr.append(bd)

para("UNIVERSIDAD NACIONAL MAYOR DE SAN MARCOS", 15, True, align="c", before=10, after=0)
para("Universidad del Perú, Decana de América", 10.5, italic=True, align="c", after=2)
rule(para("Facultad de Ingeniería de Sistemas e Informática", 12.5, True, align="c", after=26))
para("Asignatura: Inteligencia Artificial", 12, align="c", after=0)
para("Docente: Prof. David Mauricio", 12, align="c", after=0)
para("Semestre académico 2026-II", 12, align="c", after=40)
para("CARTERA DE PROYECTOS DE INTELIGENCIA ARTIFICIAL PARA CAMPOSOL", 17, True, align="c", after=4, color=GREEN)
para("Resiliencia ante El Niño Costero 2026-2027", 14, True, italic=True, align="c", after=36)
para("EQUIPO 2  ·  SECTOR AGROEXPORTACIÓN", 11.5, True, align="c", after=8, color=GREEN)

def cover_team():
    t = doc.add_table(rows=1, cols=3); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = t._tbl.tblPr; bd = OxmlElement("w:tblBorders")
    for edge, sz in (("top", "12"), ("bottom", "12"), ("insideH", "4")):
        e = OxmlElement("w:" + edge)
        for k, v in (("val", "single"), ("sz", sz), ("space", "0"), ("color", "1B5E20" if sz == "12" else "BFBFBF")): e.set(qn("w:" + k), v)
        bd.append(e)
    tblPr.append(bd)
    widths = (Cm(8.2), Cm(3.0), Cm(2.6))
    def fill(cells, vals, bold=False, head=False):
        for i, v in enumerate(vals):
            c = cells[i]; c.width = widths[i]; c.text = ""
            p = c.paragraphs[0]; p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(3)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.CENTER
            set_font(p.add_run(v), 10 if head else 11, bold or head)
            if head: shade(c, "E8F0E9")
    fill(t.rows[0].cells, ("Apellidos y nombres", "Código", "Rol"), head=True)
    for a, n, cod, rol in INTEGRANTES_DET:
        fill(t.add_row().cells, (f"{a}, {n}", cod, rol), bold=(rol == "Líder"))
    t.autofit = False

cover_team()
# QR hacia la versión interactiva de la cartera (GitHub Pages)
import segno
QR_PNG = os.path.join(os.path.dirname(__file__), "..", "entregables", "landing", "qr.png")
segno.make(LANDING_URL, error="m").save(QR_PNG, scale=10, border=2, dark="#123B2A")
qp = doc.add_paragraph(); qp.alignment = WD_ALIGN_PARAGRAPH.CENTER
qp.paragraph_format.space_before = Pt(22); qp.paragraph_format.space_after = Pt(0)
qp.add_run().add_picture(QR_PNG, width=Cm(3.0))
para("Versión interactiva: " + LANDING_URL.replace("https://", ""), 10, italic=True, align="c", after=0, color=GREEN)
para("Lima, Perú — diciembre de 2026", 12, align="c", before=14)
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ---------------- RESUMEN ----------------
h1("Resumen ejecutivo")
rich([("Se propone una cartera de cuatro proyectos de inteligencia artificial para Camposol, el mayor exportador de "
       "arándano del Perú, orientada a enfrentar el ", False), ("Fenómeno El Niño Costero 2026-2027", True),
      (", cuya probabilidad de alcanzar la categoría “muy fuerte” es de 63 % (NOAA) y que ya redujo la proyección "
       "nacional de arándano a 366 mil t. Siguiendo una ruta metodológica de siete pasos, se priorizaron ", False),
      ("AgroClima-IA, RiegoSmart, FitoVision y MercadoIA", True),
      (", soportados por una plataforma de datos común. La cartera cubre las once características de una empresa exitosa, "
       f"requiere una inversión estimada de {usd(INV_TOTAL)} en 18 meses y proyecta un ROI estimado a tres años de "
       f"{ROI_3A*100:.0f} %, alineado con el propósito “Trabajamos el campo para mejorar vidas”.", False)])

# ---------------- I. HOJA DE RUTA ----------------
h1("I. Hoja de Ruta (Ruta Metodológica)")
para("La cartera se obtuvo aplicando la siguiente secuencia; la salida de cada paso es la entrada del siguiente.",
     align="j")
pasos = ["1. Análisis del sector", "2. Identificación de la empresa", "3. Levantamiento de necesidades",
         "4. Mapeo con características de éxito", "5. Selección de tecnologías IA", "6. Priorización", "7. Formulación de la cartera"]
t = doc.add_table(rows=1, cols=7); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, s in enumerate(pasos):
    c = t.rows[0].cells[i]; c.text = ""; shade(c, SHADE if i % 2 == 0 else "E8F5E9")
    p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(0)
    set_font(p.add_run(s), 9, True)
para("Figura 1. Ruta metodológica para la formulación de la cartera.", 9, italic=True, align="c", after=4, spacing=1.0)

# I.1
h2("I.1 Análisis del sector")
rich([("La agroexportación es uno de los motores de la economía peruana: en 2026 alcanzaría un récord cercano a ", False),
      ("US$ 15,300 millones", True), (" (CIEN-ADEX, en El Comercio, 2026), liderada por arándano, palta, uva y cítricos, "
       "producidos principalmente en La Libertad, Ica, Piura y Lambayeque y destinados a EE. UU., la Unión Europea y China. "
       "Sin embargo, el sector enfrenta en 2026-2027 su mayor riesgo desde 2023: el ", False), ("Fenómeno El Niño Costero", True),
      (". El ENFEN activó la alerta oficial en febrero de 2026, y Proarándanos redujo su proyección de exportación de arándano "
       "2026-27 a 366 mil t (−4.4 %), pese a un crecimiento de 15 % del área, reconociendo que el impacto “viene siendo más severo "
       "de lo anticipado” (Agraria.pe, 2026b). La Tabla 1 resume los factores críticos.", False)])
table(["Factor crítico", "Evidencia 2026", "Impacto en la empresa"],
      [(("" + f[0],)) + f[1:] for f in FACTORES], widths=[3.2, 7.8, 5.0],
      caption="Tabla 1. Factores críticos del sector agroexportador 2026-2027")
para("Conclusión del análisis: el sector ya no compite solo por volumen, sino por su capacidad de predecir, anticipar y "
     "adaptarse al clima. Esto convierte a la IA en una necesidad estratégica y no en un lujo tecnológico.", align="j")

# I.2
h2("I.2 Identificación de la empresa: Camposol")
rich([("Camposol es una agroexportadora peruana integrada verticalmente (campo, packing y comercialización), con operaciones "
       "en La Libertad y Piura, y expansión en Uruguay y Colombia. Fue el ", False), ("principal exportador de arándano", True),
      (" de La Libertad en la campaña 2025/26, con 46.4 millones de kg (26 % de la región) (Agraria.pe, 2026a), y en 2026/27 "
       "creció 631 % en despachos a China con su marca Kai Péi Guǒ (Portal Frutícola, 2026b). Cuenta con una base digital "
       "inicial: el programa InnovAcción con Google (Agraria.pe, 2025) y un data center modular de Huawei.", False)])
rich([("Propósito: ", True), (PROPOSITO + ".", False)], after=1)
rich([("Visión: ", True), (VISION + ".", False)], after=1)
rich([("Misión propuesta", True), (" (elaborada a partir del propósito y la visión corporativos publicados)", False), (": ", True), (MISION + ".", False)])
table(["Cód.", "Objetivo estratégico", "Indicador", "Vínculo con propósito / visión"],
      [o for o in OBJETIVOS], widths=[1.2, 6.0, 4.4, 4.4], center_cols=(0,),
      caption="Tabla 2. Objetivos estratégicos propuestos para Camposol")

# I.3
h2("I.3 Levantamiento de necesidades")
para("Se aplicó un análisis documental del sector y de la cadena de valor de Camposol bajo el escenario El Niño 2026-27, "
     "identificando, para cada eslabón, la brecha entre la situación actual y la deseada.", align="j")
table(["N.°", "Eslabón", "Situación actual (brecha)", "Situación deseada", "Oportunidad IA"],
      NECESIDADES, widths=[1.0, 2.6, 5.4, 4.0, 3.0], center_cols=(0,),
      caption="Tabla 3. Necesidades identificadas en la cadena de valor")

# I.4
h2("I.4 Mapeo con las características de éxito")
para("Cada necesidad se relacionó con las once características de una empresa exitosa (C1 a C11). "
     "● indica impacto alto y ○ impacto medio.", align="j")
codes = [c for c, _ in CARACT]
rows = []
for n, *_ in NECESIDADES:
    rows.append([n] + [{2: "●", 1: "○"}.get(MATRIZ_NC[n].get(c, 0), "") for c in codes])
table(["Nec."] + codes, rows, widths=[1.3] + [1.35] * 11, center_cols=tuple(range(12)), size=9,
      caption="Tabla 4. Matriz necesidades × características de éxito")
para("C1 Rentabilidad · C2 Eficiencia · C3 Agilidad · C4 Innovación · C5 Modernidad · C6 Sostenibilidad · "
     "C7 Excelencia operativa · C8 Enfoque en el cliente · C9 Competitividad · C10 Resiliencia · C11 Ética y transparencia.",
     9, italic=True, spacing=1.0, after=4)
para("Las características más críticas ante El Niño son Resiliencia (C10), Rentabilidad (C1), Sostenibilidad (C6) y "
     "Excelencia operativa (C7). Las ocho necesidades cubren las once características, lo que garantiza que la cartera "
     "resultante impulse a Camposol de manera integral y no solo en un frente.", align="j")

# I.5
h2("I.5 Selección de tecnologías de IA")
table(["Nec.", "Tecnología IA", "Técnica / modelo", "Datos requeridos"],
      TECNOLOGIAS, widths=[1.2, 3.4, 5.2, 6.2], center_cols=(0,),
      caption="Tabla 5. Tecnologías de IA aplicables por necesidad")

# I.6
h2("I.6 Priorización de proyectos")
rich([("Las tecnologías se agruparon en siete proyectos candidatos, evaluados en escala 1-5 (5 = más favorable) con cuatro "
       "criterios: ", False), ("Impacto (40 %)", True), (" en los objetivos estratégicos y la mitigación de El Niño; ", False),
      ("Costo (20 %)", True), (", inverso a la inversión; ", False), ("Tiempo (20 %)", True),
      (", inverso al plazo para generar valor; y ", False), ("Complejidad (20 %)", True),
      (", inversa a la dificultad técnica y de datos. Puntaje = 0.4·I + 0.2·C + 0.2·T + 0.2·X.", False)])
rows = []
for c in sorted(CANDIDATOS, key=puntaje, reverse=True):
    sel = "Sí" if c[0] in ("P1", "P2", "P3", "P4") else "No"
    rows.append([c[1], c[2], c[3], c[4], c[5], (f"{puntaje(c):.1f}",) if sel == "Sí" else f"{puntaje(c):.1f}", sel, c[6]])
table(["Proyecto candidato", "I", "C", "T", "X", "Total", "Sel.", "Justificación"], rows,
      widths=[4.4, 0.7, 0.7, 0.7, 0.7, 1.1, 0.9, 6.8], center_cols=(1, 2, 3, 4, 5, 6),
      caption="Tabla 6. Matriz de priorización ponderada")
para("Se seleccionaron los cuatro proyectos con puntaje ≥ 3.6. En la matriz impacto-esfuerzo, AgroClima-IA y MercadoIA "
     "son estratégicos de alto impacto, RiegoSmart y FitoVision son ganancias rápidas por su tecnología madura, y AgroCopilot, "
     "FríoAlerta y CosechaPlan quedan en cartera futura. Los cuatro seleccionados cubren las once características (sección II-E).",
     align="j")

# I.7
h2("I.7 Formulación de la cartera")
rich([("La cartera se estructura en tres horizontes: ", False), ("H1 (0-6 meses)", True),
      (": AgroClima-IA y el piloto de trampas de FitoVision, por la urgencia de El Niño; ", False), ("H2 (6-12 meses)", True),
      (": MercadoIA y RiegoSmart; ", False), ("H3 (12-18 meses)", True),
      (": escalamiento de FitoVision a packing y réplica en Uruguay y Colombia. Las sinergias son explícitas: el pronóstico de "
       "cosecha de AgroClima-IA alimenta a MercadoIA, y las alertas térmicas activan a RiegoSmart y FitoVision. Todos los proyectos "
       "comparten la plataforma ", False), (PLATAFORMA["nombre"], True), (": " + PLATAFORMA["desc"], False)])

# ---------------- II. CARTERA ----------------
h1("II. Cartera de Proyectos de IA")
h2("A. Resumen de la cartera")
rows = [[p["id"], p["nombre"], p["sub"], p["tecnologia"], ", ".join(p["caracts"]), p["horizonte"], usd(p["inversion"])]
        for p in PROYECTOS]
rows.append(["—", PLATAFORMA["nombre"], "Plataforma de datos y MLOps", "Lakehouse en la nube + borde", "C4, C5, C11",
             "H1", usd(PLATAFORMA["inversion"])])
table(["N.°", "Proyecto", "Problema que resuelve", "Tecnología IA", "Caract.", "Hor.", "Inversión (est.)"], rows,
      widths=[1.0, 2.5, 4.3, 3.6, 2.1, 1.0, 1.8], center_cols=(0, 5), caption="Tabla 7. Cartera de proyectos de IA")

h2("B. Fichas de proyecto")
for p in PROYECTOS:
    para(f"{p['id']}. {p['nombre']}: {p['sub']}", 11, True, before=4, after=1, color=GREEN)
    rich([("Objetivo: ", True), (p["objetivo"], False)], after=1)
    rich([("Problema y relación con El Niño: ", True), (p["problema"], False)], after=1)
    rich([("Solución IA: ", True), (f"{p['tecnologia']}. " + p["solucion"], False)], after=1)
    rich([("Alineamiento: ", True), (p["alineamiento"], False)], after=1)
    table(["Característica de éxito", "KPI", "Línea base (est.)", "Meta", "Plazo"], p["kpis"],
          widths=[3.6, 5.4, 2.6, 2.2, 2.2], center_cols=(2, 3, 4), size=9)
    rich([("Inversión y retorno (estimados): ", True),
          (f"inversión {usd(p['inversion'])}, OPEX {usd(p['opex'])}/año, beneficio {usd(p['beneficio'])}/año, "
           f"ROI anual en régimen ≈ {roi_anual(p)*100:.0f} %. Supuesto: {p['supuesto']}", False)], after=1)
    rich([("Riesgos y mitigación: ", True),
          ("; ".join(f"{r} → {m}" for r, m in p["riesgos"]) + ".", False)])

h2("C. Hoja de ruta de implementación")
table(["Componente"] + TRIMESTRES, [[g] + ["■" if x else "" for x in v] for g, v in GANTT],
      widths=[5.5] + [1.75] * 6, center_cols=tuple(range(1, 7)),
      caption="Tabla 8. Cronograma por trimestres 2027-2028")

h2("D. Presupuesto y retorno de la cartera (estimados)")
rich([("Inversión total: ", True), (f"{usd(INV_TOTAL)} (cuatro proyectos y plataforma); ", False),
      ("OPEX: ", True), (f"{usd(OPEX_ANUAL)}/año; ", False),
      ("beneficio en régimen: ", True), (f"{usd(BEN_ANUAL)}/año. Con una rampa de beneficios de US$ 1.5 M (2027), US$ 4.5 M (2028) "
       f"y US$ 5.5 M (2029), el ", False), ("ROI estimado a tres años", True),
      (f" es (11.5 − 2.3 − 1.2) / 2.3 ≈ {ROI_3A*100:.0f} %, con recuperación de la inversión en aproximadamente 14 meses. "
       "Supuesto general: los beneficios equivalen a una fracción pequeña del valor exportado de Camposol y se validarán en los pilotos.", False)])

h2("E. Matriz de cobertura de características de éxito")
rows = [[k] + [{2: "●", 1: "○"}.get(v.get(c, 0), "") for c in codes] for k, v in COBERTURA.items()]
table(["Proyecto"] + codes, rows, widths=[2.6] + [1.22] * 11, center_cols=tuple(range(1, 12)), size=9,
      caption="Tabla 9. Cobertura de la cartera sobre las 11 características de una empresa exitosa")

h2("F. Gobierno de la cartera")
bullet(" bajo la Vicepresidencia de Transformación, Innovación y Nuevos Negocios, con un tablero mensual de los KPIs de las características de éxito.", "PMO de IA")
bullet(" (gerencias agrícola, comercial, TI y finanzas) que revisa avance, valor capturado y reasignación de presupuesto.", "Comité de cartera trimestral")
bullet(": auditoría de sesgo y explicabilidad (SHAP) para el 100 % de los modelos, protección de datos (Ley 29733) y decisión final humana.", "Comité de ética y datos")
bullet(": monitoreo de deriva de modelos y reentrenamiento por campaña.", "MLOps")

# ---------------- III. CONCLUSIONES ----------------
h1("III. Conclusiones")
bullet(" El Niño 2026-27 es una amenaza real y cuantificada para Camposol; la IA permite pasar de reaccionar a anticipar.", "Pertinencia:")
bullet(" cuatro proyectos priorizados con criterios explícitos (impacto, costo, tiempo y complejidad) cubren las once características de una empresa exitosa.", "Integralidad:")
bullet(" cada proyecto se vincula con un objetivo estratégico y con el propósito “Trabajamos el campo para mejorar vidas” y la visión de ser proveedor “referente y de vanguardia”.", "Alineamiento:")
bullet(f" inversión estimada de {usd(INV_TOTAL)} con un ROI a tres años cercano a {ROI_3A*100:.0f} %, sujeto a validación en pilotos.", "Valor:")
bullet(" el gobierno de la cartera asegura un uso ético, transparente y sostenible de la IA.", "Responsabilidad:")

# ---------------- REFERENCIAS ----------------
h1("Referencias")
for r in REFERENCIAS:
    p = para(r, 10, spacing=1.0, after=2, align="j")
    p.paragraph_format.left_indent = Cm(0.8); p.paragraph_format.first_line_indent = Cm(-0.8)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
doc.save(OUT)
print("OK", os.path.abspath(OUT))
