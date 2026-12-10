# -*- coding: utf-8 -*-
"""Genera la presentación (10 láminas, 16:9) desde content.py: python scripts/build_pptx.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from content import *
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "entregables", "Presentacion_Cartera_IA_Camposol.pptx")
QR = os.path.join(HERE, "..", "entregables", "landing", "qr.png")

# ---------- identidad visual (misma que la landing) ----------
FOREST, INK, LEAF, LEAF_L = "123B2A", "0E2219", "2F7D4F", "E3EFE6"
HEAT, HEAT_L, MUTE, LINE, SOFT, WHITE = "E2552D", "FBE6DE", "5E6E64", "D9DED9", "F3F5F2", "FFFFFF"
PCOL = {"P1": "E2552D", "P2": "2B7FB8", "P3": "2F7D4F", "P4": "C99A2E"}
HEAD, BODY = "Cambria", "Calibri"
L, C, R = PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.RIGHT
TOP, MID, BOT = MSO_ANCHOR.TOP, MSO_ANCHOR.MIDDLE, MSO_ANCHOR.BOTTOM

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
rgb = lambda h: RGBColor.from_string(h)


def text(s, x, y, w, h, paras, size=14, color=INK, bold=False, font=BODY, align=L, anchor=TOP, italic=False, space=0):
    """paras: str | list de párrafos; cada párrafo es str o lista de (texto, {opciones})."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if isinstance(paras, str):
        paras = [paras]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if space: p.space_after = Pt(space)
        runs = [(para, {})] if isinstance(para, str) else para
        for t, o in runs:
            r = p.add_run(); r.text = t; f = r.font
            f.name = o.get("font", font); f.size = Pt(o.get("size", size)); f.bold = o.get("bold", bold)
            f.italic = o.get("italic", italic); f.color.rgb = rgb(o.get("color", color))
    return tb


def box(s, x, y, w, h, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, line=None):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(1)
    else: sh.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = radius
    sh.shadow.inherit = False
    return sh


def badge(s, x, y, d, label, fill, color=WHITE, size=14):
    """Motivo visual de la presentación: código dentro de un círculo."""
    box(s, x, y, d, d, fill, MSO_SHAPE.OVAL)
    text(s, x, y, d, d, label, size, color, True, BODY, C, MID)


def header(s, n, kicker, title, dark=False):
    text(s, 0.6, 0.42, 9.5, 0.3, kicker.upper(), 11, HEAT if not dark else "FFB59C", True)
    text(s, 0.6, 0.72, 12.1, 0.9, title, 30, WHITE if dark else INK, True, HEAD)
    text(s, 0.6, 7.0, 8, 0.25, "Cartera de IA para Camposol · Resiliencia ante El Niño 2026-2027", 10,
         "9FB3A7" if dark else MUTE)
    text(s, 11.7, 7.0, 1.03, 0.25, f"{n} / 10", 10, "9FB3A7" if dark else MUTE, align=R)


def bg(s, color):
    f = s.background.fill; f.solid(); f.fore_color.rgb = rgb(color)


def notes(s, t):
    s.notes_slide.notes_text_frame.text = t


M = lambda x: f"US$ {x/1e6:.1f} M" if x >= 1e6 else f"US$ {x/1e3:.0f} mil"

# =====================================================================
# 1. CARÁTULA
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, FOREST)
text(s, 0.7, 0.55, 8, 0.3, "UNIVERSIDAD NACIONAL MAYOR DE SAN MARCOS", 12, "FFB59C", True)
text(s, 0.7, 0.85, 8, 0.3, "Facultad de Ingeniería de Sistemas e Informática · Inteligencia Artificial · 2026-II", 12, "C9D6CE")
text(s, 0.7, 1.75, 8.3, 1.9, [[("Del campo que reacciona al campo que ", {}), ("anticipa", {"italic": True, "color": "FFB59C"})]],
     44, WHITE, True, HEAD)
text(s, 0.7, 3.65, 8, 0.9, "Cartera de proyectos de inteligencia artificial para Camposol frente a El Niño Costero 2026-2027",
     18, "DCE6E0")
# equipo
text(s, 0.7, 4.75, 6, 0.3, "EQUIPO 2 · SECTOR AGROEXPORTACIÓN", 11, "FFB59C", True)
y = 5.1
for a, n, cod, rol in INTEGRANTES_DET:
    text(s, 0.7, y, 5.2, 0.32, [[(f"{a}, {n}", {"bold": rol == "Líder"}),
                                  ("   · Líder" if rol == "Líder" else "", {"color": "FFB59C", "size": 12})]], 14, WHITE)
    text(s, 6.0, y, 1.4, 0.32, cod, 14, "C9D6CE", align=R)
    y += 0.36
text(s, 0.7, 6.65, 8, 0.3, "Docente: Prof. David Mauricio  ·  Lima, diciembre de 2026", 12, "C9D6CE")
# QR
box(s, 9.55, 1.75, 3.1, 3.75, WHITE, radius=0.06)
s.shapes.add_picture(QR, Inches(9.9), Inches(2.0), Inches(2.4), Inches(2.4))
text(s, 9.7, 4.5, 2.8, 0.3, "Versión interactiva", 14, FOREST, True, align=C)
text(s, 9.7, 4.82, 2.8, 0.5, "Escanee para explorar la cartera y el simulador", 11, MUTE, align=C)
notes(s, "Buenos días, profesor. Somos el Equipo 2. Presentamos una cartera de cuatro proyectos de inteligencia "
         "artificial para Camposol, el mayor exportador de arándano de La Libertad, con un objetivo: que la empresa pase "
         "de reaccionar a anticipar frente a El Niño Costero 2026-2027. El código QR abre la versión interactiva.")

# =====================================================================
# 2. EL PROBLEMA
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 2, "El problema", "El Niño ya está recortando la oferta agroexportadora")
stats = [("63 %", "probabilidad de un El Niño “muy fuerte” entre noviembre y enero", "NOAA · alerta ENFEN desde feb-2026"),
         ("−4.4 %", "exportación proyectada de arándano 2026-27, aunque el área creció 15 %", "Proarándanos, oct-2026"),
         ("−24 %", "caída de las exportaciones de arándano con El Niño 2023", "Precedente, campaña 2023-24")]
for i, (v, d, src) in enumerate(stats):
    x = 0.6 + i * 4.1
    box(s, x, 1.85, 3.85, 2.85, HEAT_L)
    text(s, x + 0.35, 2.1, 3.2, 1.1, v, 60, HEAT, True, HEAD)
    text(s, x + 0.35, 3.25, 3.2, 0.9, d, 15, INK)
    text(s, x + 0.35, 4.2, 3.2, 0.3, src, 11, MUTE, italic=True)
box(s, 0.6, 5.05, 12.1, 1.6, SOFT)
impacts = [("Calor", "estrés térmico y cosechas adelantadas hasta 2 meses"),
           ("Plagas", "el calor favorece la mosca de la fruta"),
           ("Mercado", "precios volátiles y aranceles de EE.\u00a0UU.")]
for i, (k, d) in enumerate(impacts):
    x = 0.95 + i * 3.95
    badge(s, x, 5.42, 0.85, str(i + 1), FOREST, size=18)
    text(s, x + 1.05, 5.4, 2.7, 0.35, k, 16, INK, True)
    text(s, x + 1.05, 5.75, 2.75, 0.7, d, 13, MUTE)
notes(s, "El ENFEN activó la alerta en febrero y la NOAA estima 63 % de probabilidad de un evento muy fuerte. "
         "Proarándanos ya bajó su proyección 4.4 %, aunque hay 15 % más de área, y en 2023 la caída fue de 24 %. "
         "El impacto llega por tres vías: calor, plagas y mercado. Conclusión: el sector ya no compite solo por volumen, "
         "sino por su capacidad de anticipar el clima.")

# =====================================================================
# 3. LA EMPRESA
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 3, "La empresa", "Camposol: líder en arándano, con la visión de ir a la vanguardia")
ident = [("Propósito", "“Trabajamos el campo para mejorar vidas”", "Camposol, 2025"),
         ("Visión", "“Ser el proveedor referente y de vanguardia de alimentos saludables y frescos para las familias del mundo”", "Camposol, 2021"),
         ("Misión propuesta", "Producir y comercializar, de forma integrada y sostenible, alimentos frescos y saludables, "
                              "generando valor para colaboradores, comunidades, clientes y accionistas mediante la innovación", "Elaborada a partir del propósito y la visión")]
y = 1.8
for k, v, src in ident:
    h = 1.12 if k != "Misión propuesta" else 1.5
    box(s, 0.6, y, 6.3, h, LEAF_L)
    text(s, 0.9, y + 0.15, 5.8, 0.3, k.upper(), 11, LEAF, True)
    text(s, 0.9, y + 0.43, 5.8, h - 0.5, [[(v, {}), (f"   {src}", {"size": 10, "color": MUTE, "italic": True})]], 14, INK)
    y += h + 0.18
text(s, 7.35, 1.8, 5.3, 0.3, "OBJETIVOS ESTRATÉGICOS PROPUESTOS", 11, LEAF, True)
oe_short = ["Resiliencia climática: menos volumen perdido por El Niño", "Eficiencia hídrica y operación sostenible",
            "Calidad e inocuidad de clase mundial", "Crecimiento y diversificación de mercados", "Transformación digital basada en datos"]
for i, t in enumerate(oe_short):
    yy = 2.2 + i * 0.86
    badge(s, 7.35, yy, 0.62, f"OE{i+1}", HEAT if i == 0 else FOREST, size=12)
    text(s, 8.15, yy, 4.6, 0.62, t, 15, INK, anchor=MID)
text(s, 7.35, 6.55, 5.4, 0.3, "46.4 M kg de arándano en 2025/26 · 26 % de La Libertad · China +631 %", 12, MUTE, italic=True)
notes(s, "Camposol es una agroexportadora integrada verticalmente y el principal exportador de arándano de La Libertad. "
         "Tomamos su propósito y su visión publicados; la misión es una propuesta nuestra porque no encontramos un "
         "enunciado oficial vigente. De ahí salen cinco objetivos estratégicos; el primero, la resiliencia climática, "
         "es el que guía toda la cartera.")

# =====================================================================
# 4. MÉTODO
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 4, "Ruta metodológica", "Siete pasos llevaron de la evidencia a la cartera")
steps = [("Análisis del sector", "5 factores críticos de 2026"), ("Identificación de la empresa", "Propósito, visión y 5 OE"),
         ("Levantamiento de necesidades", "8 brechas en la cadena de valor"), ("Mapeo con características de éxito", "Matriz 8 × 11"),
         ("Selección de tecnologías IA", "Modelo y datos por necesidad"), ("Priorización", "Impacto, costo, tiempo, complejidad"),
         ("Formulación de la cartera", "4 proyectos + plataforma")]
w = 1.62
for i, (t, o) in enumerate(steps):
    x = 0.6 + i * 1.75
    if i < 6:
        ln = s.shapes.add_connector(1, Inches(x + 1.15), Inches(2.55), Inches(x + 1.75 + 0.45), Inches(2.55))
        ln.line.color.rgb = rgb(LINE); ln.line.width = Pt(2)
    badge(s, x + 0.45, 2.1, 0.9, str(i + 1), HEAT if i == 5 else FOREST, size=24)
    text(s, x, 3.2, w, 0.85, t, 14, INK, True, align=C)
    text(s, x, 4.05, w, 0.7, o, 12, MUTE, align=C)
box(s, 0.6, 5.2, 12.1, 1.35, SOFT)
text(s, 0.95, 5.4, 11.4, 1.0, [[("Por qué funciona: ", {"bold": True, "color": FOREST}),
                                ("la salida de cada paso es la entrada del siguiente. Ningún proyecto entra a la cartera sin una "
                                 "necesidad que lo justifique, una característica de éxito que mejore y un puntaje que lo priorice.", {})]],
     15, INK, anchor=MID)
notes(s, "Seguimos siete pasos encadenados: analizamos el sector, identificamos a Camposol, levantamos ocho necesidades "
         "en su cadena de valor, las mapeamos con las once características de una empresa exitosa, elegimos tecnologías "
         "concretas, priorizamos con criterios ponderados y formulamos la cartera. Así cada proyecto queda trazable.")

# =====================================================================
# 5. NECESIDADES
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 5, "Necesidades", "Ocho brechas en la cadena de valor que la IA puede cerrar")
need_short = [("Pronóstico de cosecha manual e incierto", "Campo"), ("Riego por calendario, sin detectar estrés", "Riego"),
              ("Detección tardía de mosca de la fruta", "Sanidad"), ("Inspección de calidad manual y variable", "Packing"),
              ("Mercados asignados por experiencia", "Comercial"), ("Cadena de frío sin alertas anticipadas", "Logística"),
              ("Trazabilidad y reportes ESG manuales", "Cumplimiento"), ("Datos en silos y decisiones lentas", "Conocimiento")]
for i, (t, e) in enumerate(need_short):
    col, row = i % 4, i // 4
    x, y = 0.6 + col * 3.07, 1.85 + row * 2.0
    cov = MATRIZ_NC[f"N{i+1}"]
    box(s, x, y, 2.87, 1.8, SOFT)
    badge(s, x + 0.25, y + 0.25, 0.6, f"N{i+1}", FOREST, size=12)
    text(s, x + 1.0, y + 0.28, 1.75, 0.55, e.upper(), 11, LEAF, True, anchor=MID)
    text(s, x + 0.25, y + 0.95, 2.45, 0.8, t, 14, INK)
text(s, 0.6, 6.0, 12.1, 0.8, [[("Mapeo con las 11 características de éxito: ", {"bold": True, "color": FOREST}),
                               ("las ocho brechas cubren las once. Las más críticas ante El Niño son resiliencia, rentabilidad, "
                                "sostenibilidad y excelencia operativa.", {})]], 15, INK)
notes(s, "Recorrimos la cadena de valor de Camposol, del campo a la comercialización, y encontramos ocho brechas. "
         "Cada una se mapeó con las once características de una empresa exitosa; entre las ocho las cubren todas. "
         "Las más críticas frente a El Niño son resiliencia, rentabilidad, sostenibilidad y excelencia operativa.")

# =====================================================================
# 6. PRIORIZACIÓN (gráfico nativo)
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 6, "Priorización", "Cuatro de siete candidatos superan el umbral de 3.6")
cands = sorted(CANDIDATOS, key=lambda c: puntaje(c))  # de menor a mayor: la barra mayor queda arriba
cd = CategoryChartData(); cd.categories = [c[1].split(" (")[0] for c in cands]
cd.add_series("Puntaje", [puntaje(c) for c in cands])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.5), Inches(1.75), Inches(7.6), Inches(4.9), cd)
ch = gf.chart; ch.has_legend = False; ch.has_title = False
ch.font.name = BODY; ch.font.size = Pt(13); ch.font.color.rgb = rgb(INK)
plot = ch.plots[0]; plot.gap_width = 55; plot.has_data_labels = True
dl = plot.data_labels; dl.number_format = "0.00"; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(13); dl.font.bold = True
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 5; va.has_major_gridlines = False; va.visible = False
ca = ch.category_axis; ca.format.line.fill.background(); ca.tick_labels.font.size = Pt(13)
for i, c in enumerate(cands):
    pt = plot.series[0].points[i]; pt.format.fill.solid()
    pt.format.fill.fore_color.rgb = rgb(LEAF if puntaje(c) >= 3.6 else "BCC6BF")
# criterios
box(s, 8.5, 1.8, 4.2, 2.75, SOFT)
text(s, 8.8, 1.98, 3.7, 0.3, "CRITERIOS (ESCALA 1-5)", 11, LEAF, True)
for i, (k, wv) in enumerate([("Impacto", "40 %"), ("Costo", "20 %"), ("Tiempo", "20 %"), ("Complejidad", "20 %")]):
    yy = 2.4 + i * 0.47
    text(s, 8.8, yy, 2.4, 0.4, k, 15, INK, anchor=MID)
    text(s, 11.2, yy, 1.2, 0.4, wv, 15, FOREST, True, HEAD, R, MID)
box(s, 8.5, 4.75, 4.2, 1.9, FOREST)
text(s, 8.8, 4.92, 3.7, 0.3, "ANÁLISIS DE SENSIBILIDAD", 11, "FFB59C", True)
text(s, 8.8, 5.25, 3.7, 1.3, [[("100 %", {"size": 30, "bold": True, "font": HEAD, "color": WHITE})],
                               [("de las combinaciones de pesos con el impacto como criterio dominante eligen la misma cartera", {})]],
     13, "DCE6E0")
notes(s, "Evaluamos siete candidatos con cuatro criterios ponderados: impacto 40 %, costo, tiempo y complejidad 20 % cada uno. "
         "Pasan los cuatro con puntaje de 3.6 o más. Para validar que la elección no depende de los pesos, simulamos miles de "
         "combinaciones: siempre que el impacto sea el criterio de mayor peso, la cartera es la misma. Se puede probar en la web.")

# =====================================================================
# 7. LA CARTERA
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 7, "La cartera", "Cuatro proyectos de IA sobre una plataforma de datos común")
short_prob = {"P1": "Anticipa El Niño y pronostica la cosecha por lote", "P2": "Riega según la necesidad real del cultivo",
              "P3": "Detecta la mosca de la fruta y defectos en packing", "P4": "Asigna cada semana el volumen al mejor mercado"}
for i, p in enumerate(PROYECTOS):
    x = 0.6 + i * 3.07
    col = PCOL[p["id"]]
    box(s, x, 1.8, 2.87, 3.75, SOFT)
    badge(s, x + 0.25, 2.05, 0.75, p["id"], col, size=15)
    text(s, x + 1.15, 2.05, 1.6, 0.75, f"Horizonte {p['horizonte']}", 11, MUTE, True, anchor=MID)
    text(s, x + 0.25, 2.95, 2.45, 0.45, p["nombre"], 20, INK, True, HEAD)
    text(s, x + 0.25, 3.42, 2.45, 0.85, short_prob[p["id"]], 14, INK)
    text(s, x + 0.25, 4.3, 2.45, 0.6, p["tecnologia"], 12, MUTE, italic=True)
    text(s, x + 0.25, 4.95, 2.45, 0.4, [[(M(p["inversion"]), {"bold": True, "color": col}), ("  inversión", {"size": 11, "color": MUTE})]], 15, INK)
box(s, 0.6, 5.75, 12.1, 0.9, FOREST)
text(s, 0.95, 5.75, 11.5, 0.9, [[("Camposol AgroData Hub  ", {"bold": True, "font": HEAD, "size": 17}),
                                 ("lakehouse en la nube (Google) + borde (data center Huawei) + MLOps  ·  ", {}),
                                 (M(PLATAFORMA["inversion"]), {"bold": True, "color": "FFB59C"})]], 14, WHITE, anchor=MID)
notes(s, "La cartera tiene cuatro proyectos. AgroClima-IA anticipa El Niño y pronostica la cosecha; RiegoSmart optimiza "
         "el riego; FitoVision detecta plagas y defectos con visión artificial; MercadoIA asigna el volumen al mejor mercado. "
         "Comparten una plataforma de datos que aprovecha la alianza con Google y el data center de Huawei que Camposol ya tiene. "
         "Además hay sinergias: el pronóstico de AgroClima alimenta a MercadoIA.")

# =====================================================================
# 8. KPIs
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 8, "Metas", "Cada proyecto se mide con KPIs de las características de éxito")
for i, p in enumerate(PROYECTOS):
    col_, row_ = i % 2, i // 2
    x, y = 0.6 + col_ * 6.15, 1.8 + row_ * 2.5
    col = PCOL[p["id"]]
    box(s, x, y, 5.95, 2.3, SOFT)
    badge(s, x + 0.25, y + 0.22, 0.6, p["id"], col, size=12)
    text(s, x + 1.0, y + 0.22, 4.7, 0.6, p["nombre"], 18, INK, True, HEAD, anchor=MID)
    for j, k in enumerate(p["kpis"][:2]):
        yy = y + 0.92 + j * 0.68
        base = "Base 2026" if k[2].startswith("100 %") else k[2]
        text(s, x + 0.3, yy, 3.0, 0.55, [[(k[1], {})], [(k[0], {"size": 11, "color": MUTE})]], 13, INK)
        text(s, x + 3.2, yy, 2.5, 0.55, [[(base, {"color": MUTE, "size": 13}), ("  →  ", {"color": MUTE}),
                                          (k[3], {"bold": True, "color": col, "size": 17})]], 13, INK, align=R, anchor=MID)
text(s, 0.6, 6.68, 12, 0.3, "Líneas base y metas estimadas, a validar en los pilotos. Las fichas completas están en el informe.", 11, MUTE, italic=True)
notes(s, "Cada proyecto tiene KPIs con línea base y meta, tomados de los indicadores de las características de éxito. "
         "Por ejemplo, AgroClima-IA baja el tiempo de respuesta ante una alerta climática de 10 a 3 días; FitoVision detecta "
         "brotes en menos de 24 horas en lugar de 7 días. Son estimaciones que se validan en los pilotos.")

# =====================================================================
# 9. HOJA DE RUTA Y RETORNO
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
roi_pct = round(ROI_3A * 100)
header(s, 9, "Implementación y retorno", f"En 18 meses, la cartera rinde un ROI estimado de {roi_pct} %")
gx, gy, lw, cw = 0.6, 1.95, 2.75, 0.85
for j, q in enumerate(TRIMESTRES):
    text(s, gx + lw + j * cw, gy, cw, 0.3, q, 11, MUTE, True, align=C)
gcol = lambda t: PCOL.get(t[:2], FOREST if t.startswith("Agro") else "8A9A90")
for i, (t, bars) in enumerate(GANTT):
    yy = gy + 0.42 + i * 0.56
    lab = t.replace(" (piloto trampas → packing)", "").replace(" (plataforma)", "").replace("Escalamiento (Uruguay, Colombia)", "Réplica Uruguay y Colombia")
    text(s, gx, yy, lw - 0.1, 0.45, lab, 13, INK, anchor=MID)
    for j, on in enumerate(bars):
        if on:
            box(s, gx + lw + j * cw + 0.04, yy + 0.08, cw - 0.08, 0.3, gcol(t), radius=0.3)
text(s, 0.6, 6.2, 7.9, 0.4, [[("H1 (0-6 m): ", {"bold": True}), ("lo urgente por El Niño.  ", {}),
                               ("H2 (6-12 m): ", {"bold": True}), ("escala el valor.  ", {}),
                               ("H3 (12-18 m): ", {"bold": True}), ("packing y réplica.", {})]], 12, MUTE)
kp = [(M(INV_TOTAL), "inversión total"), (M(BEN_ANUAL) + "/año", "beneficio en régimen"), (f"{roi_pct} %", "ROI a 3 años")]
for i, (v, l) in enumerate(kp):
    yy = 1.85 + i * 1.3
    box(s, 8.85, yy, 3.85, 1.12, FOREST if i == 2 else SOFT)
    text(s, 9.15, yy + 0.12, 3.4, 0.6, v, 30, WHITE if i == 2 else FOREST, True, HEAD)
    text(s, 9.15, yy + 0.7, 3.4, 0.3, l, 13, "DCE6E0" if i == 2 else MUTE)
text(s, 8.85, 5.95, 3.85, 0.8, "Se recupera en 3 años aun capturando solo el 31 % del beneficio estimado.", 13, INK, True)
notes(s, "La implementación es de 18 meses en tres horizontes. Primero la plataforma y AgroClima-IA, por la urgencia de "
         "El Niño. La inversión estimada es de 2.3 millones de dólares, con un beneficio en régimen de 5.5 millones al año y "
         f"un ROI a tres años cercano a {roi_pct} %. Incluso si solo se capturara el 31 % del beneficio, la inversión se recupera.")

# =====================================================================
# 10. COBERTURA Y CIERRE
# =====================================================================
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
header(s, 10, "Conclusión", "La cartera cubre las 11 características de una empresa exitosa")
codes = [c for c, _ in CARACT]
rows = list(COBERTURA.keys())
mx, my, rl, cw2, rh = 0.6, 1.95, 2.05, 0.48, 0.52
for j, c in enumerate(codes):
    text(s, mx + rl + j * cw2, my, cw2, 0.3, c, 11, MUTE, True, align=C)
for i, r in enumerate(rows):
    yy = my + 0.38 + i * rh
    lab = f"{r} {next(p['nombre'] for p in PROYECTOS if p['id'] == r)}" if r.startswith("P") else "Plataforma"
    text(s, mx, yy, rl - 0.1, rh - 0.08, lab, 13, INK, True, anchor=MID)
    for j, c in enumerate(codes):
        v = COBERTURA[r].get(c, 0)
        box(s, mx + rl + j * cw2 + 0.04, yy + 0.02, cw2 - 0.08, rh - 0.1, {2: LEAF, 1: "9CC5A9", 0: "EEF0EC"}[v], radius=0.15)
leg_y = my + 0.45 + len(rows) * rh
text(s, mx, leg_y, 7.4, 0.9, "C1 Rentabilidad · C2 Eficiencia · C3 Agilidad · C4 Innovación · C5 Modernidad · C6 Sostenibilidad · "
                             "C7 Excelencia operativa · C8 Enfoque en el cliente · C9 Competitividad · C10 Resiliencia · C11 Ética y transparencia",
     11, MUTE)
box(s, mx, leg_y + 0.95, 0.22, 0.22, LEAF, radius=0.2); text(s, mx + 0.3, leg_y + 0.92, 1.4, 0.3, "Impacto alto", 11, MUTE)
box(s, mx + 1.6, leg_y + 0.95, 0.22, 0.22, "9CC5A9", radius=0.2); text(s, mx + 1.9, leg_y + 0.92, 1.6, 0.3, "Impacto medio", 11, MUTE)
box(s, 8.6, 1.85, 4.1, 4.8, FOREST)
text(s, 8.95, 2.1, 3.5, 0.3, "EN SÍNTESIS", 11, "FFB59C", True)
concl = [("Pertinente", "responde a una amenaza real y cuantificada"), ("Trazable", "cada proyecto nace de una necesidad y un puntaje"),
         ("Rentable", f"ROI estimado de {roi_pct} % a tres años"), ("Responsable", "IA explicable, con revisión humana y Ley 29733")]
for i, (k, d) in enumerate(concl):
    yy = 2.5 + i * 0.85
    text(s, 8.95, yy, 3.5, 0.8, [[(k, {"bold": True, "font": HEAD, "size": 17, "color": WHITE})], [(d, {})]], 13, "DCE6E0")
s.shapes.add_picture(QR, Inches(8.95), Inches(5.85), Inches(0.7), Inches(0.7))
text(s, 9.8, 5.85, 2.8, 0.7, "Explore la versión interactiva", 12, WHITE, True, anchor=MID)
notes(s, "Para cerrar: entre los cuatro proyectos y la plataforma se cubren las once características de una empresa exitosa. "
         "La cartera es pertinente, trazable, rentable y responsable. En una frase: llevamos a Camposol de reaccionar a "
         "anticipar, fiel a su propósito, trabajar el campo para mejorar vidas. Muchas gracias.")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
prs.save(OUT)
print("OK", os.path.abspath(OUT))
