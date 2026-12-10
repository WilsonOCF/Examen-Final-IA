# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from content import *
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = os.path.join(os.path.dirname(__file__), "..", "entregables", "Presentacion_Cartera_IA_Camposol.pptx")
DG, G, OR, LG, WH, TX = (RGBColor(0x1B, 0x5E, 0x20), RGBColor(0x43, 0xA0, 0x47), RGBColor(0xF5, 0x7C, 0x00),
                         RGBColor(0xE8, 0xF5, 0xE9), RGBColor(255, 255, 255), RGBColor(0x26, 0x32, 0x38))
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BL = prs.slide_layouts[6]

def box(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = fill
    else: sh.fill.background()
    if line: sh.line.color.rgb = line
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    return sh

def text(s, x, y, w, h, t, size=16, bold=False, color=TX, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, shape=None):
    sh = shape or s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08)
    lines = t if isinstance(t, list) else [t]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln; r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = color; r.font.name = "Calibri"
    return sh

def header(s, n, title, sub=None):
    box(s, 0, 0, 13.333, 1.05, DG)
    box(s, 0, 1.05, 13.333, 0.07, OR)
    text(s, 0.5, 0.18, 11.5, 0.7, title, 28, True, WH, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 12.2, 0.3, 0.9, 0.5, f"{n}/10", 14, False, WH, PP_ALIGN.RIGHT)
    if sub: text(s, 0.5, 1.2, 12.3, 0.5, sub, 15, False, G)
    text(s, 0.5, 7.05, 12.3, 0.35, "Equipo 2 · UNMSM-FISI · Inteligencia Artificial 2026.2 · Cartera de IA para Camposol",
         10, False, RGBColor(0x75, 0x75, 0x75))

def notes(s, t): s.notes_slide.notes_text_frame.text = t

def tbl(s, x, y, w, h, headers, rows, size=12, colw=None):
    gt = s.shapes.add_table(len(rows) + 1, len(headers), Inches(x), Inches(y), Inches(w), Inches(h)).table
    for j, hd in enumerate(headers):
        c = gt.cell(0, j); c.text = hd; c.fill.solid(); c.fill.fore_color.rgb = DG
        for p in c.text_frame.paragraphs:
            p.alignment = PP_ALIGN.CENTER
            for r in p.runs: r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = WH
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row):
            c = gt.cell(i, j); c.text = str(v); c.fill.solid(); c.fill.fore_color.rgb = LG if i % 2 else WH
            for p in c.text_frame.paragraphs:
                if j > 0 and len(str(v)) <= 6: p.alignment = PP_ALIGN.CENTER
                for r in p.runs: r.font.size = Pt(size); r.font.color.rgb = TX
    if colw:
        for j, cw in enumerate(colw): gt.columns[j].width = Inches(cw)
    return gt

# 1 CARÁTULA
s = prs.slides.add_slide(BL)
box(s, 0, 0, 13.333, 7.5, DG); box(s, 0, 5.0, 13.333, 0.08, OR)
text(s, 0.8, 0.5, 11.7, 0.5, "UNMSM · Facultad de Ingeniería de Sistemas e Informática · IA 2026.2 · Examen Final (Partes B y C)", 14, False, WH)
text(s, 0.8, 1.5, 11.7, 1.6, "Cartera de Proyectos de IA para CAMPOSOL", 44, True, WH)
text(s, 0.8, 3.0, 11.7, 0.8, "Resiliencia ante El Niño Costero 2026-2027", 28, False, RGBColor(0xFF, 0xCC, 0x80))
text(s, 0.8, 4.0, 11.7, 0.6, "Sector 23: Agroexportación · Prof. David Mauricio", 18, False, WH)
text(s, 0.8, 5.4, 11.7, 1.2, ["Equipo N.° 2", "Carrazco Wilson (líder) · Ordinola Adrian · Quispe Paolo · Cruz Maycol"], 18, False, WH)
notes(s, "Buenos días, profesor. Somos el Equipo 2 y trabajamos el sector 23, agroexportación. Elegimos a Camposol, el mayor "
         "exportador de arándano del Perú, y un problema muy actual: el Fenómeno El Niño Costero 2026-2027. Nuestra propuesta es "
         "una cartera de cuatro proyectos de inteligencia artificial que ayudan a Camposol a ser más exitosa, alineada con su "
         "propósito y su visión. Presentaremos la ruta metodológica, la priorización y el impacto esperado.")

# 2 CONTEXTO
s = prs.slides.add_slide(BL); header(s, 2, "El desafío: El Niño Costero 2026-2027", "Una amenaza real y cuantificada para la agroexportación")
for i, (num, lab) in enumerate([("63 %", "probabilidad de El Niño “muy fuerte” (NOAA, nov-ene)"),
                                ("−4.4 %", "proyección de exportación de arándano 2026-27, pese a +15 % de área (Proarándanos)"),
                                ("−24 %", "caída de exportaciones de arándano con El Niño 2023")]):
    x = 0.6 + i * 4.15
    box(s, x, 1.9, 3.85, 2.9, LG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x, 2.1, 3.85, 1.3, num, 60, True, OR, PP_ALIGN.CENTER)
    text(s, x + 0.2, 3.5, 3.45, 1.2, lab, 15, False, TX, PP_ALIGN.CENTER)
text(s, 0.6, 5.1, 12.1, 1.8, ["• Estrés térmico, cosechas adelantadas (uva de Piura: ~2 meses) y menor rendimiento",
                              "• El calor favorece la mosca de la fruta → riesgo fitosanitario y de mercados",
                              "• Precios volátiles, aranceles de EE. UU. y logística deficiente en el norte"], 17)
notes(s, "El contexto es crítico. El ENFEN activó la alerta en febrero y la NOAA estima 63 % de probabilidad de un Niño muy fuerte. "
         "Proarándanos ya bajó la proyección nacional a 366 mil toneladas, 4.4 % menos aunque el área crece 15 %. En 2023 la caída "
         "fue de 24 %. Además, el calor favorece plagas como la mosca de la fruta y adelanta cosechas. Por eso Camposol necesita "
         "predecir y anticipar, no solo reaccionar.")

# 3 CAMPOSOL
s = prs.slides.add_slide(BL); header(s, 3, "Camposol: identidad estratégica", "Mayor exportador de arándano de La Libertad: 46.4 M kg (26 %) · China +631 %")
for i, (k, v) in enumerate([("Propósito", "“Trabajamos el campo para mejorar vidas”"),
                            ("Visión", "“Ser el proveedor referente y de vanguardia de alimentos saludables y frescos para las familias del mundo”"),
                            ("Misión*", "Producir y comercializar de forma integrada y sostenible alimentos frescos y saludables, generando valor mediante la innovación")]):
    y = 1.85 + i * 1.12
    box(s, 0.5, y, 1.8, 0.95, G); text(s, 0.5, y, 1.8, 0.95, k, 16, True, WH, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    box(s, 2.3, y, 4.6, 0.95, LG); text(s, 2.35, y, 4.5, 0.95, v, 12, False, TX, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.5, 5.25, 6.4, 0.4, "*Misión formulada por el equipo a partir del propósito y la visión.", 10, False, G)
text(s, 7.3, 1.8, 5.6, 0.45, "Objetivos estratégicos", 18, True, DG)
for i, o in enumerate(OBJETIVOS):
    y = 2.35 + i * 0.9
    box(s, 7.3, y, 0.8, 0.75, OR, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 7.3, y, 0.8, 0.75, o[0], 14, True, WH, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    text(s, 8.2, y, 4.8, 0.75, o[1].split(":")[0], 14, False, TX, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Camposol es una agroexportadora integrada verticalmente, líder en arándano con 26 % de La Libertad y en fuerte expansión "
         "en China. Su propósito es trabajar el campo para mejorar vidas, y su visión es ser proveedor referente y de vanguardia. "
         "No hallamos una misión oficial vigente, así que la formulamos a partir de ambas. Definimos cinco objetivos estratégicos, "
         "que van de la resiliencia climática a la transformación digital.")

# 4 HOJA DE RUTA
s = prs.slides.add_slide(BL); header(s, 4, "Hoja de ruta metodológica", "Siete pasos: la salida de cada uno es la entrada del siguiente")
pasos = [("1", "Análisis del sector"), ("2", "Identificación de la empresa"), ("3", "Levantamiento de necesidades"),
         ("4", "Mapeo con Tabla 1"), ("5", "Selección de tecnologías IA"), ("6", "Priorización"), ("7", "Formulación de la cartera")]
desc = ["Factores críticos 2026", "Misión, visión, 5 OE", "8 necesidades por eslabón", "Matriz N × 11 características",
        "Modelos y datos por necesidad", "Impacto, costo, tiempo, complejidad", "4 proyectos + plataforma"]
for i, (n, t) in enumerate(pasos):
    x = 0.35 + i * 1.82
    sh = box(s, x, 2.3, 1.72, 2.0, DG if i % 2 == 0 else G, shape=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
    text(s, x + 0.25, 2.3, 1.3, 2.0, [n, t], 13, True, WH, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    text(s, x, 4.5, 1.72, 1.2, desc[i], 12, False, TX, PP_ALIGN.CENTER)
notes(s, "Seguimos siete pasos. Primero analizamos el sector e identificamos a Camposol con su misión, visión y objetivos. Luego "
         "levantamos ocho necesidades en la cadena de valor y las mapeamos con las once características de una empresa exitosa. "
         "Después seleccionamos las tecnologías de IA aplicables, priorizamos siete candidatos con cuatro criterios y formulamos "
         "una cartera de cuatro proyectos con una plataforma de datos común.")

# 5 NECESIDADES Y MAPEO
s = prs.slides.add_slide(BL); header(s, 5, "Necesidades y mapeo con las características de éxito", "● impacto alto  ○ impacto medio")
codes = [c for c, _ in CARACT]
rows = [[f"{n[0]} {n[1]}"] + [{2: "●", 1: "○"}.get(MATRIZ_NC[n[0]].get(c, 0), "") for c in codes] for n in NECESIDADES]
tbl(s, 0.4, 1.75, 12.5, 4.4, ["Necesidad"] + codes, rows, 12, [3.7] + [0.8] * 11)
text(s, 0.4, 6.25, 12.5, 0.7, "C1 Rentab. · C2 Eficiencia · C3 Agilidad · C4 Innovación · C5 Modernidad · C6 Sostenib. · "
     "C7 Exc. operativa · C8 Cliente · C9 Competitiv. · C10 Resiliencia · C11 Ética. Las 8 necesidades cubren las 11 características.", 12, False, G)
notes(s, "Identificamos ocho necesidades, desde el pronóstico de cosecha hasta la gestión del conocimiento. Las cruzamos con las once "
         "características del examen. Las más críticas ante El Niño son resiliencia, rentabilidad, sostenibilidad y excelencia "
         "operativa. Lo importante es que las ocho necesidades cubren las once características, lo que asegura una mejora integral.")

# 6 PRIORIZACIÓN
s = prs.slides.add_slide(BL); header(s, 6, "Selección de tecnologías y priorización", "Puntaje = 0.4·Impacto + 0.2·Costo + 0.2·Tiempo + 0.2·Complejidad (1-5, 5 = favorable)")
rows = []
for c in sorted(CANDIDATOS, key=puntaje, reverse=True):
    rows.append([c[1], c[2], c[3], c[4], c[5], f"{puntaje(c):.1f}", "✔" if c[0] in ("P1", "P2", "P3", "P4") else "—"])
tbl(s, 0.5, 1.8, 12.3, 4.2, ["Proyecto candidato", "Impacto", "Costo", "Tiempo", "Complej.", "Total", "Selec."], rows, 13,
    [6.3, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])
text(s, 0.5, 6.15, 12.3, 0.8, "Tecnologías: LightGBM, Temporal Fusion Transformer, YOLOv8, Sentinel-2 (NDVI/NDWI) + IoT, OR-Tools (MILP), LLM + RAG", 14, True, DG)
notes(s, "Para cada necesidad elegimos tecnologías concretas, como LightGBM, Temporal Fusion Transformer, YOLOv8, imágenes Sentinel-2 y "
         "OR-Tools. Agrupamos todo en siete candidatos y los evaluamos con impacto al 40 % y costo, tiempo y complejidad al 20 % cada uno. "
         "Seleccionamos los cuatro con puntaje igual o mayor a 3.6. AgroCopilot, FríoAlerta y CosechaPlan quedan para una siguiente etapa.")

# 7 CARTERA
s = prs.slides.add_slide(BL); header(s, 7, "La cartera: 4 proyectos + 1 plataforma", "Horizontes H1 (0-6 m), H2 (6-12 m), H3 (12-18 m)")
cols = [OR, G, DG, RGBColor(0x00, 0x69, 0x5C)]
for i, p in enumerate(PROYECTOS):
    x = 0.4 + i * 3.15
    box(s, x, 1.8, 3.0, 0.9, cols[i]); text(s, x, 1.8, 3.0, 0.9, [p["nombre"], p["horizonte"]], 18, True, WH, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    box(s, x, 2.7, 3.0, 2.9, LG)
    text(s, x + 0.1, 2.8, 2.8, 2.8, [p["sub"], "", p["tecnologia"], "", "Caract.: " + ", ".join(p["caracts"]),
                                     "Inversión: " + usd(p["inversion"]) + " (est.)"], 13, False, TX)
box(s, 0.4, 5.8, 12.45, 1.0, DG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.5, 5.8, 12.25, 1.0, f"Plataforma común: {PLATAFORMA['nombre']}: lakehouse en la nube (alianza Google) + borde (Huawei) + MLOps · "
     f"{usd(PLATAFORMA['inversion'])}", 15, True, WH, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
notes(s, "Nuestra cartera tiene cuatro proyectos. AgroClima-IA es la alerta temprana y el pronóstico de cosecha. RiegoSmart hace riego de "
         "precisión. FitoVision detecta plagas y defectos con visión artificial. MercadoIA pronostica precios y optimiza a qué mercado "
         "va cada fruta. Todos comparten la plataforma AgroData Hub, que aprovecha la alianza con Google y el data center Huawei. "
         "Hay sinergias: el pronóstico de AgroClima-IA alimenta a MercadoIA.")

# 8 KPIs
s = prs.slides.add_slide(BL); header(s, 8, "KPIs y metas por proyecto (Tabla 1)", "Líneas base y metas estimadas por el equipo")
for i, p in enumerate(PROYECTOS):
    x, y = 0.4 + (i % 2) * 6.3, 1.75 + (i // 2) * 2.6
    box(s, x, y, 6.1, 2.45, LG, cols[i], MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x + 0.15, y + 0.05, 5.8, 0.45, p["nombre"], 17, True, cols[i])
    lines = [f"• {k[1]}: {k[2]} → {k[3]}  ({k[0].split()[0]})" for k in p["kpis"]]
    text(s, x + 0.15, y + 0.5, 5.8, 1.9, lines, 12, False, TX)
notes(s, "Cada proyecto tiene KPIs tomados directamente de la Tabla 1 del examen. Por ejemplo, AgroClima-IA baja el error de pronóstico "
         "de 25 % a 10 % y el tiempo de respuesta de diez a tres días. RiegoSmart reduce 20 % la huella hídrica. FitoVision detecta "
         "brotes en menos de 24 horas y reduce 50 % los rechazos. MercadoIA sube 2 puntos el margen y lleva el OTIF a 96 %. "
         "Las líneas base son estimaciones.")

# 9 GANTT Y ROI
s = prs.slides.add_slide(BL); header(s, 9, "Hoja de ruta, presupuesto y retorno", "Implementación en 18 meses (2027-2028)")
x0, cw = 4.4, 1.0
for j, t in enumerate(TRIMESTRES):
    box(s, x0 + j * cw, 1.75, cw - 0.05, 0.45, DG); text(s, x0 + j * cw, 1.75, cw - 0.05, 0.45, t, 12, True, WH, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
for i, (g, v) in enumerate(GANTT):
    y = 2.3 + i * 0.6
    text(s, 0.4, y, 4.0, 0.5, g, 13, False, TX, anchor=MSO_ANCHOR.MIDDLE)
    for j, on in enumerate(v):
        if on: box(s, x0 + j * cw, y + 0.08, cw - 0.05, 0.38, OR if i % 2 else G)
for i, (num, lab) in enumerate([(usd(INV_TOTAL), "Inversión total (est.)"), (usd(BEN_ANUAL) + "/año", "Beneficio en régimen (est.)"),
                                (f"{ROI_3A*100:.0f} %", "ROI a 3 años (est.)"), ("~14 meses", "Recuperación")]):
    x = 10.75; y = 1.75 + i * 1.3
    box(s, x, y, 2.2, 1.2, LG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x, y + 0.05, 2.2, 0.6, num, 18, True, OR, PP_ALIGN.CENTER)
    text(s, x, y + 0.65, 2.2, 0.5, lab, 11, False, TX, PP_ALIGN.CENTER)
text(s, 0.4, 6.15, 10.2, 0.8, "ROI = (beneficio 3 años US$ 11.5 M − inversión US$ 2.3 M − OPEX US$ 1.2 M) / inversión. Supuestos validados en pilotos.", 12, False, G)
notes(s, "La implementación toma 18 meses. Primero la plataforma y AgroClima-IA, por la urgencia de El Niño, junto con el piloto de "
         "FitoVision. Luego MercadoIA y RiegoSmart, y en 2028 el escalamiento a Uruguay y Colombia. La inversión estimada es de 2.3 "
         "millones de dólares, con un beneficio de 5.5 millones al año en régimen y un ROI a tres años cercano a 348 %. Todas son "
         "estimaciones que se validarán en los pilotos.")

# 10 COBERTURA Y CONCLUSIÓN
s = prs.slides.add_slide(BL); header(s, 10, "Impacto en las 11 características de éxito", "Conclusión: de reaccionar a anticipar")
rows = [[k] + [{2: "●", 1: "○"}.get(v.get(c, 0), "") for c in codes] for k, v in COBERTURA.items()]
tbl(s, 0.4, 1.75, 12.5, 2.9, ["Proyecto"] + codes, rows, 12, [2.6] + [0.9] * 11)
box(s, 0.4, 4.95, 12.5, 1.95, DG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
text(s, 0.6, 5.0, 12.1, 1.85, ["✔ Las 11 características cubiertas con KPIs medibles",
                               "✔ Cada proyecto alineado con un objetivo estratégico, el propósito y la visión de Camposol",
                               "✔ IA ética y gobernada: auditoría de sesgo, explicabilidad y Ley 29733",
                               "“Trabajamos el campo para mejorar vidas”, ahora con inteligencia artificial."], 16, False, WH, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Para cerrar, la matriz muestra que la cartera cubre las once características de una empresa exitosa: desde rentabilidad y "
         "resiliencia hasta ética y transparencia. Cada proyecto se alinea con un objetivo estratégico y con el propósito de Camposol. "
         "Además, proponemos un gobierno de la IA con auditoría de sesgo y protección de datos. En síntesis, la IA permite a Camposol "
         "pasar de reaccionar a anticipar frente a El Niño. Muchas gracias.")

prs.save(OUT); print("OK slides:", len(prs.slides), os.path.abspath(OUT))
