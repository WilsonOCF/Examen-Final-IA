# -*- coding: utf-8 -*-
"""Contenido único de la cartera (lo usan el Word, el PPT y la landing)."""

TITULO = "Cartera de Proyectos de IA para CAMPOSOL: Resiliencia ante El Niño Costero 2026-2027"
LANDING_URL = "https://wilsonocf.github.io/Examen-Final-IA/"
# (apellidos, nombres, código de matrícula, rol)
INTEGRANTES_DET = [
    ("Carrasco Farroñan", "Wilson Oswaldo", "24200008", "Líder"),
    ("Cruz Gavilan", "Maycol Manuel", "26200336", "Integrante"),
    ("Ordinola Moscoso", "Adrian Salvador", "23200323", "Integrante"),
    ("Quispe Arango", "Paolo Cesar", "23200324", "Integrante"),
]
INTEGRANTES = [f"{a}, {n}" + (" (líder)" if r == "Líder" else "") for a, n, _, r in INTEGRANTES_DET]

PROPOSITO = "“Trabajamos el campo para mejorar vidas” (Camposol, 2025)"
VISION = ("“Ser el proveedor referente y de vanguardia de alimentos saludables y frescos para las "
          "familias del mundo” (Camposol, 2021)")
MISION = ("Producir y comercializar, de forma integrada y sostenible, alimentos frescos y saludables "
          "desde el campo peruano hasta la mesa de las familias del mundo, generando valor para "
          "colaboradores, comunidades, clientes y accionistas mediante la innovación")

CARACT = [
    ("C1", "Rentabilidad"), ("C2", "Eficiencia"), ("C3", "Agilidad"), ("C4", "Innovación"),
    ("C5", "Modernidad"), ("C6", "Sostenibilidad"), ("C7", "Excelencia operativa"),
    ("C8", "Enfoque en el cliente"), ("C9", "Competitividad"), ("C10", "Resiliencia"),
    ("C11", "Ética y transparencia"),
]

OBJETIVOS = [
    ("OE1", "Resiliencia climática: reducir la pérdida de volumen exportable por eventos climáticos (El Niño)",
     "% de volumen perdido vs. plan de cosecha", "Propósito: proteger el empleo y el ingreso del campo"),
    ("OE2", "Eficiencia hídrica y operación sostenible",
     "m³ de agua y kg CO₂e por tonelada exportada", "Propósito: bienestar de largo plazo de comunidades"),
    ("OE3", "Calidad e inocuidad de clase mundial",
     "Tasa de defectos, rechazos fitosanitarios, CSAT", "Visión: “alimentos saludables y frescos”"),
    ("OE4", "Crecimiento y diversificación de mercados (EE. UU., UE, China)",
     "Crecimiento de ventas, % de ventas por mercado, margen", "Visión: “proveedor referente” mundial"),
    ("OE5", "Transformación digital e innovación basada en datos",
     "Nivel de madurez IA/ML, modelos IA en producción", "Visión: “de vanguardia”"),
]

FACTORES = [
    ("El Niño Costero 2026-27", "Alerta ENFEN desde feb-2026; NOAA: 63 % de probabilidad de evento “muy fuerte” (nov-ene)",
     "Estrés térmico, caída de rendimiento, cosechas adelantadas o desfasadas"),
    ("Menor oferta de arándano", "Proarándanos (oct-2026): 366 mil t, −4.4 % vs. 2025-26, pese a +15 % de área; en 2023 la caída fue −24 %",
     "Riesgo directo: Camposol es el mayor exportador de arándano"),
    ("Plagas", "El calor favorece la mosca de la fruta; ADEX exige continuidad del control fitosanitario",
     "Riesgo de rechazos y cierre de mercados"),
    ("Agua y calor", "Senamhi: estrés térmico en palta Hass en Lambayeque y La Libertad",
     "Mayor demanda hídrica y energética"),
    ("Mercado y logística", "Aranceles de EE. UU., precios volátiles, infraestructura deficiente en el norte",
     "Presión en margen y cumplimiento de pedidos"),
]

NECESIDADES = [
    ("N1", "Campo / Planeamiento", "Pronóstico de cosecha manual e incierto; el calor adelanta cosechas hasta 2 meses",
     "Pronóstico semanal por lote con error ≤10 %", "Modelos predictivos clima-rendimiento"),
    ("N2", "Campo / Riego", "Riego por calendario; estrés hídrico y térmico no detectado a tiempo",
     "Riego de precisión según necesidad real del cultivo", "IoT + satélite + ML"),
    ("N3", "Campo / Sanidad", "Monitoreo manual de trampas; detección tardía de mosca de la fruta",
     "Detección de brotes en menos de 24 h", "Visión por computadora"),
    ("N4", "Packing", "Inspección visual manual de calidad; defectos variables por turno",
     "Inspección automática y consistente", "Visión por computadora"),
    ("N5", "Comercial", "Asignación de volúmenes a mercados por experiencia; precios volátiles y oferta reducida",
     "Plan comercial óptimo basado en pronósticos", "Pronóstico + optimización"),
    ("N6", "Logística", "Cadena de frío y rutas del norte con incidencias no anticipadas",
     "Cumplimiento OTIF ≥ 96 %", "Detección de anomalías"),
    ("N7", "Corporativo / Cumplimiento", "Trazabilidad y reportes ESG manuales para UE, EE. UU. y China",
     "Trazabilidad digital y reportes auditables", "IA generativa + datos integrados"),
    ("N8", "Gestión del conocimiento", "Datos en silos; decisiones dependen de pocos expertos",
     "Plataforma de datos única y conocimiento accesible", "Plataforma de datos + LLM con RAG"),
]

# Matriz N x C (2 = ●, 1 = ○)
MATRIZ_NC = {
    "N1": {"C1": 1, "C2": 1, "C3": 2, "C5": 1, "C10": 2},
    "N2": {"C1": 1, "C2": 2, "C6": 2, "C10": 1},
    "N3": {"C6": 1, "C7": 2, "C10": 2, "C11": 1},
    "N4": {"C2": 1, "C7": 2, "C8": 2},
    "N5": {"C1": 2, "C3": 1, "C8": 1, "C9": 2},
    "N6": {"C2": 1, "C7": 1, "C8": 2, "C10": 1},
    "N7": {"C6": 2, "C8": 1, "C11": 2},
    "N8": {"C3": 1, "C4": 2, "C5": 2},
}

TECNOLOGIAS = [
    ("N1", "Aprendizaje automático y series de tiempo", "LightGBM/XGBoost + Temporal Fusion Transformer (TFT)",
     "ENFEN, SENAMHI, NOAA (Niño 1+2), estaciones propias, rendimiento histórico por lote (incl. 2017 y 2023)"),
    ("N2", "Teledetección + IoT + ML", "Índices NDVI/NDWI de Sentinel-2; regresión XGBoost de evapotranspiración",
     "Sensores de humedad de suelo, imágenes satelitales, clima, caudalímetros"),
    ("N3", "Visión por computadora", "YOLOv8 para conteo de moscas en trampas con cámara; drones multiespectrales",
     "Imágenes etiquetadas de trampas, temperatura, registros SENASA"),
    ("N4", "Visión por computadora", "CNN (YOLOv8 / EfficientNet) para clasificar defectos y calibre",
     "Imágenes de línea de packing etiquetadas por QA"),
    ("N5", "Pronóstico + investigación de operaciones", "TFT/LightGBM de precios + programación lineal entera (OR-Tools)",
     "Precios por mercado/semana, pedidos, costos logísticos, pronóstico de N1"),
    ("N6", "Detección de anomalías", "Isolation Forest / autoencoders sobre sensores de contenedores",
     "Temperatura y humedad en tránsito, GPS"),
    ("N7-N8", "IA generativa", "LLM con RAG sobre manuales, protocolos y normativa",
     "Documentos técnicos, protocolos fitosanitarios, datos de trazabilidad"),
]

# Priorización: (código, nombre, impacto, costo, tiempo, complejidad, justificación)  escala 1-5 (5 = más favorable)
CANDIDATOS = [
    ("P1", "AgroClima-IA (alerta temprana y pronóstico de cosecha)", 5, 4, 4, 3,
     "Atiende el riesgo principal (El Niño); usa datos públicos y propios ya existentes"),
    ("P4", "MercadoIA (precios y asignación de mercados)", 5, 4, 3, 3,
     "Mayor impacto en margen; depende del pronóstico de P1"),
    ("P2", "RiegoSmart (riego de precisión)", 4, 3, 4, 4,
     "Tecnología madura; requiere sensores en campo"),
    ("P3", "FitoVision (plagas y calidad con visión artificial)", 4, 3, 4, 3,
     "Crítico para inocuidad y mercados; requiere etiquetar imágenes"),
    ("P5", "AgroCopilot (asistente LLM + RAG)", 3, 4, 4, 3,
     "Mejora gestión del conocimiento; impacto indirecto"),
    ("P6", "FríoAlerta (anomalías en cadena de frío)", 3, 3, 4, 3,
     "Útil pero con impacto acotado a logística"),
    ("P7", "CosechaPlan (planificación de mano de obra)", 3, 3, 3, 3,
     "Depende de P1; beneficio menor por ahora"),
]
PESOS = {"impacto": 0.4, "costo": 0.2, "tiempo": 0.2, "complejidad": 0.2}

def puntaje(c):
    return round(c[2] * 0.4 + c[3] * 0.2 + c[4] * 0.2 + c[5] * 0.2, 2)

PROYECTOS = [
    {
        "id": "P1", "nombre": "AgroClima-IA", "sub": "Alerta temprana de El Niño y pronóstico de cosecha",
        "horizonte": "H1", "inversion": 450_000, "opex": 100_000, "beneficio": 1_500_000,
        "tecnologia": "LightGBM + Temporal Fusion Transformer",
        "caracts": ["C10", "C3", "C5", "C4", "C1"],
        "objetivo": ("Reducir a ≤10 % el error del pronóstico semanal de cosecha por lote y anticipar con 4-12 "
                     "semanas los riesgos térmicos de El Niño en todos los fundos de La Libertad y Piura antes de diciembre de 2027."),
        "problema": ("El Niño 2026-27 adelanta o reduce cosechas (uvas de Piura con ~2 meses de adelanto; arándano "
                     "con −4.4 % nacional). Sin pronóstico confiable se pierden ventanas comerciales y se sobredimensionan recursos (N1)."),
        "solucion": ("Entrada: índices ENFEN/NOAA (Niño 1+2), clima SENAMHI y estaciones propias, fenología y rendimiento "
                     "histórico por lote. Salida: pronóstico kg/ha por lote y semana, y alertas de riesgo térmico con "
                     "recomendaciones (mallas, riego de enfriamiento, poda). Usuarios: gerencia agrícola, planeamiento y comercial."),
        "alineamiento": "OE1 y OE5. Protege la producción y el empleo rural (propósito “mejorar vidas”) y hace a Camposol “de vanguardia” (visión).",
        "kpis": [
            ("C10 Resiliencia", "Tiempo de respuesta ante alerta climática", "10 días", "3 días", "12 meses"),
            ("C3 Agilidad", "Velocidad de replanificación de cosecha", "7 días", "24 h", "9 meses"),
            ("C5 Modernidad", "Error de pronóstico de cosecha (MAPE)", "25 %", "≤ 10 %", "12 meses"),
            ("C1 Rentabilidad", "Volumen exportable rescatado", "0 t", "300 t/año", "18 meses"),
        ],
        "supuesto": ("Volumen en riesgo ≈ 7,500 t (15 % de 50 mil t, estimación del CEO); se rescata el 4 % "
                     "(300 t) a US$ 5,000/t ≈ US$ 1.5 M/año."),
        "riesgos": [
            ("Datos históricos incompletos por lote", "Imputación, estaciones adicionales y reentrenamiento mensual"),
            ("Ético: sesgo del modelo hacia fundos con más datos", "Validación por fundo, explicabilidad SHAP y revisión humana"),
        ],
    },
    {
        "id": "P2", "nombre": "RiegoSmart", "sub": "Riego de precisión contra el estrés hídrico y térmico",
        "horizonte": "H2", "inversion": 600_000, "opex": 120_000, "beneficio": 900_000,
        "tecnologia": "IoT + Sentinel-2 (NDVI/NDWI) + XGBoost",
        "caracts": ["C6", "C2", "C10", "C1"],
        "objetivo": ("Reducir 20 % el consumo de agua por tonelada y 15 % la energía de bombeo en 2,000 ha piloto "
                     "de arándano y palta hacia junio de 2028, sin pérdida de rendimiento."),
        "problema": ("El calor de El Niño eleva la evapotranspiración; el riego por calendario genera estrés o "
                     "desperdicio. Senamhi alerta estrés térmico en palta Hass en el norte (N2)."),
        "solucion": ("Entrada: sensores de humedad de suelo (LoRaWAN), índices NDVI/NDWI de Sentinel-2, clima y caudal. "
                     "Salida: lámina de riego recomendada por sector y día, y mapa de estrés. Usuarios: jefes de riego y agrónomos."),
        "alineamiento": "OE2. Cuida el agua de las comunidades del valle (propósito) y responde a exigencias ambientales de los mercados.",
        "kpis": [
            ("C6 Sostenibilidad", "Huella hídrica (m³/t)", "100 % (base 2026)", "−20 %", "18 meses"),
            ("C6 Sostenibilidad", "Huella de carbono por bombeo (kg CO₂e/t)", "100 %", "−15 %", "18 meses"),
            ("C2 Eficiencia", "Eficiencia de aplicación de riego", "70 %", "85 %", "12 meses"),
            ("C2 Eficiencia", "Productividad (t/ha)", "100 %", "+5 %", "18 meses"),
        ],
        "supuesto": "Ahorro de agua, energía y fertirriego más 3 % de productividad en 2,000 ha ≈ US$ 0.9 M/año.",
        "riesgos": [
            ("Conectividad limitada en campo", "Red LoRaWAN y procesamiento en el borde (data center Huawei)"),
            ("Resistencia al cambio del personal", "Piloto con agrónomos líderes y capacitación"),
        ],
    },
    {
        "id": "P3", "nombre": "FitoVision", "sub": "Plagas (mosca de la fruta) y calidad con visión artificial",
        "horizonte": "H1-H3", "inversion": 550_000, "opex": 100_000, "beneficio": 1_100_000,
        "tecnologia": "YOLOv8 + drones multiespectrales",
        "caracts": ["C7", "C11", "C8", "C6"],
        "objetivo": ("Detectar brotes de mosca de la fruta en menos de 24 h y reducir 50 % los rechazos fitosanitarios "
                     "y 30 % los reclamos de calidad hacia junio de 2028."),
        "problema": ("El calor de El Niño favorece la mosca de la fruta (ADEX); el conteo manual de trampas tarda "
                     "días y la inspección en packing es variable (N3, N4)."),
        "solucion": ("Entrada: imágenes de trampas con cámara, vuelos de drones, temperatura e imágenes de la línea de "
                     "packing. Salida: conteo automático, mapa de riesgo de plaga, alertas y clasificación de defectos. "
                     "Usuarios: sanidad vegetal, QA y packing."),
        "alineamiento": "OE3. Garantiza “alimentos saludables y frescos” (visión) y la confianza de clientes y autoridades sanitarias.",
        "kpis": [
            ("C7 Excelencia operativa", "Tiempo de detección de brote", "7 días", "< 24 h", "12 meses"),
            ("C7 Excelencia operativa", "Tasa de defectos en packing", "4.0 %", "2.5 %", "18 meses"),
            ("C11 Ética y transparencia", "Rechazos e interceptaciones fitosanitarias", "100 % (base 2026)", "−50 %", "18 meses"),
            ("C8 Enfoque en el cliente", "CSAT de clientes importadores", "80", "88", "18 meses"),
        ],
        "supuesto": "Menores rechazos, pérdidas por plaga y reclamos ≈ 1 % del valor exportado de las líneas piloto ≈ US$ 1.1 M/año.",
        "riesgos": [
            ("Ético: privacidad de trabajadores captados por cámaras y drones", "Anonimización, política de uso y Ley 29733"),
            ("Falsos negativos del modelo", "Umbral conservador y validación humana y SENASA"),
        ],
    },
    {
        "id": "P4", "nombre": "MercadoIA", "sub": "Pronóstico de precios y asignación óptima de mercados",
        "horizonte": "H2", "inversion": 400_000, "opex": 80_000, "beneficio": 2_000_000,
        "tecnologia": "Temporal Fusion Transformer + OR-Tools (MILP)",
        "caracts": ["C1", "C9", "C8", "C10", "C3"],
        "objetivo": ("Aumentar 2 % el precio promedio realizado y 2 pp el margen bruto, con OTIF ≥ 96 %, "
                     "asignando cada semana el volumen a EE. UU., UE y China hacia diciembre de 2027."),
        "problema": ("Con El Niño cae la oferta y suben los precios (Danper); sumado a aranceles de EE. UU. y la "
                     "expansión en China (+631 %), asignar volúmenes por experiencia deja valor en la mesa (N5, N6)."),
        "solucion": ("Entrada: precios por mercado y semana, pedidos, costos logísticos, aranceles y el pronóstico de "
                     "cosecha de AgroClima-IA. Salida: plan semanal de asignación por mercado, cliente y ruta, con "
                     "escenarios. Usuarios: gerencia comercial y logística."),
        "alineamiento": "OE4. Consolida a Camposol como “proveedor referente” para las familias del mundo (visión).",
        "kpis": [
            ("C1 Rentabilidad", "Margen bruto", "Base 2026", "+2 pp", "12 meses"),
            ("C9 Competitividad", "Crecimiento de ventas en Asia", "Base 2026", "+25 %", "18 meses"),
            ("C8 Enfoque en el cliente", "Cumplimiento de pedidos OTIF", "88 %", "96 %", "12 meses"),
            ("C10 Resiliencia", "Concentración máxima por mercado", "> 50 %", "≤ 40 %", "18 meses"),
        ],
        "supuesto": "+2 % de precio promedio sobre ~US$ 100 M de ventas gestionadas ≈ US$ 2.0 M/año.",
        "riesgos": [
            ("Shocks fuera de lo histórico (aranceles)", "Escenarios y decisión final humana"),
            ("Ético: trato inequitativo a clientes pequeños", "Restricciones de equidad contractual en el optimizador"),
        ],
    },
]

PLATAFORMA = {"nombre": "Camposol AgroData Hub", "inversion": 300_000, "opex": 0,
              "desc": ("Lakehouse en la nube (aprovechando la alianza InnovAcción con Google) con procesamiento "
                       "en el borde (data center Huawei), MLOps y catálogo de datos. Habilita C4, C5 y C11.")}

# Cobertura P x C (2 = ●, 1 = ○)
COBERTURA = {
    "P1": {"C1": 1, "C3": 2, "C4": 2, "C5": 2, "C10": 2, "C11": 1},
    "P2": {"C1": 1, "C2": 2, "C5": 1, "C6": 2, "C10": 1},
    "P3": {"C2": 1, "C6": 1, "C7": 2, "C8": 2, "C10": 1, "C11": 2},
    "P4": {"C1": 2, "C3": 1, "C8": 2, "C9": 2, "C10": 1},
    "AgroData Hub": {"C4": 1, "C5": 2, "C11": 2},
}

# La lista de características de cada proyecto (Tabla 7) se deriva de COBERTURA (Tabla 9) para que coincidan:
# primero las de impacto alto (●) y luego las de impacto medio (○), respetando el orden declarado.
for _p in PROYECTOS:
    _cov = COBERTURA[_p["id"]]
    _orden = _p["caracts"] + [c for c in _cov if c not in _p["caracts"]]
    _p["caracts"] = sorted([c for c in _orden if c in _cov], key=lambda c: -_cov[c])

TRIMESTRES = ["T1-27", "T2-27", "T3-27", "T4-27", "T1-28", "T2-28"]
GANTT = [
    ("AgroData Hub (plataforma)", [1, 1, 1, 0, 0, 0]),
    ("P1 AgroClima-IA", [1, 1, 1, 1, 0, 0]),
    ("P3 FitoVision (piloto trampas → packing)", [0, 1, 1, 1, 1, 1]),
    ("P4 MercadoIA", [0, 0, 1, 1, 1, 0]),
    ("P2 RiegoSmart", [0, 0, 1, 1, 1, 1]),
    ("Escalamiento (Uruguay, Colombia)", [0, 0, 0, 0, 1, 1]),
]

INV_TOTAL = sum(p["inversion"] for p in PROYECTOS) + PLATAFORMA["inversion"]   # 2.3 M
OPEX_ANUAL = sum(p["opex"] for p in PROYECTOS)                                    # 0.4 M
BEN_ANUAL = sum(p["beneficio"] for p in PROYECTOS)                                # 5.5 M
BEN_3A = 1_500_000 + 4_500_000 + 5_500_000                                        # rampa 2027-2029
ROI_3A = (BEN_3A - INV_TOTAL - 3 * OPEX_ANUAL) / INV_TOTAL

def roi_anual(p):
    return (p["beneficio"] - p["opex"]) / p["inversion"]

def usd(x):
    return f"US$ {x/1_000_000:.2f} M" if x >= 1_000_000 else f"US$ {x/1000:.0f} mil"

REFERENCIAS = [
    "Agraria.pe. (2026a, 17 de febrero). La Libertad concentra 49 % de las exportaciones de arándanos. https://agraria.pe/noticias/la-libertad-concentra-49-de-las-exportaciones-de-arandanos-e-41679",
    "Agraria.pe. (2026b, 1 de octubre). Proyección de exportaciones de arándano peruano cae a 366 mil t. https://agraria.pe/noticias/proyeccion-de-exportaciones-de-arandano-peruano-cae-a-366-mi-43213",
    "Agraria.pe. (2026c, 27 de febrero). ADEX exige fortalecer gestión sanitaria e infraestructura. https://agraria.pe/noticias/adex-exige-fortalecer-gestion-sanitaria-e-infraestructura-an-41748",
    "Agraria.pe. (2025, 4 de marzo). Camposol desarrolla un kick-off de InnovAcción en colaboración con Google. https://agraria.pe/noticias/camposol-desarrolla-un-kick-off-de-inovaccion-en-colaboracio-38717",
    "Bloomberg. (2026, 4 de marzo). El Niño’s bad weather risks blunting Peru’s farm-export boom. https://www.bloomberg.com/news/articles/2026-03-04/el-nino-s-bad-weather-risks-blunting-peru-s-farm-export-boom",
    "Camposol. (2021). Reporte de sostenibilidad 2021. https://landmatrix.org/media/uploads/CAMP_ISCAMP2021ESP.pdf",
    "Camposol. (2025). Investor relations: Our mission. https://camposol.gcs-web.com/",
    "El Comercio. (2026). Agroexportaciones peruanas alcanzarían récord de US$ 15,300 millones en 2026. https://elcomercio.pe/economia/agroexportaciones-peruanas-alcanzarian-record-de-us-15300-millones-en-2026-pero-con-crecimiento-moderado-noticia/",
    "FreshPlaza. (2026). Grapes in Piura harvested nearly two months earlier than in 2025 because of El Niño. https://www.freshplaza.com/article/9871047/",
    "Gestión. (2026). Danper prevé menor oferta inicial por El Niño, pero mejores precios. https://gestion.pe/economia/empresas/arandanos-en-peru-agroexportadora-peruana-danper-preve-menor-oferta-inicial-por-el-nino-pero-mejores-precios-noticia/",
    "Portal Frutícola. (2026a, 7 de abril). Niño Costero en Perú: ¿cuál es el impacto en el agro? https://www.portalfruticola.com/noticias/2026/04/07/nino-costero-peru/",
    "Portal Frutícola. (2026b, 18 de agosto). Camposol inicia campaña de arándanos a China y consolida marca Kai Péi Guǒ. https://www.portalfruticola.com/noticias/2026/08/18/arandano-camposol-cn/",
]
