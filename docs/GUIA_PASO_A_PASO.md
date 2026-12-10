# GUÍA PASO A PASO: Cartera de Proyectos de IA para CAMPOSOL (Equipo 2, Sector 23)

**Cómo usarla:** abre Claude Code en `C:\Users\ASUS\Desktop\Examen_Final_IA` y pega **un prompt por fase**.
Cada fase guarda un archivo en `entregables/` y se detiene. Revisen el resultado (máximo 1-2 minutos) y pasen a la siguiente.
Si algo falla, se retoma desde el último archivo guardado y no se pierde lo avanzado.

**Eje del caso:** "Resiliencia climática ante El Niño Costero 2026-27". El Niño funciona como paraguas que incluye
calor, agua, plagas, cosechas desfasadas y precios, y eso permite cubrir las 11 características de la Tabla 1.

## Cronograma (90 min)

| Min | Fase | Archivo de salida |
|---|---|---|
| 0-3 | F0 Arranque | `entregables/` creado y librerías instaladas |
| 3-13 | F1 Sector y empresa (I.1, I.2) | `01_sector_empresa.md` |
| 13-23 | F2 Necesidades y mapeo (I.3, I.4) | `02_necesidades_mapeo.md` |
| 23-33 | F3 Tecnologías y priorización (I.5, I.6). **El equipo decide los proyectos** | `03_tecnologias_priorizacion.md` |
| 33-48 | F4 Cartera (I.7 y II) | `04_cartera.md` |
| 48-63 | **En paralelo, en 2 o 3 laptops:** F5 Word, F6 PPT, F7 Landing | `.docx`, `.pptx`, `.html` |
| 63-75 | F8 Control de calidad y guion de exposición | `08_guion_exposicion.md` |
| 75-90 | Margen, ajustes y **subida al Drive** | |

> Paralelo: cuando exista `04_cartera.md`, abran Claude Code en otras laptops (la misma carpeta compartida o
> copiada) y lancen F5, F6 y F7 a la vez. Con una sola laptop: F5, luego F6, y F7 solo si sobra tiempo.

---

## F0: Arranque (pegar primero)

```
Vas a ayudarnos a desarrollar el Examen Final de IA (Partes B y C). Trabajaremos POR FASES: en cada fase haces
SOLO lo que pido, guardas el archivo y te DETIENES con un resumen de máximo 6 líneas. No adelantes fases.

1. Lee completo docs/CONTEXTO_EXAMEN.md (requisitos, Tabla 1, datos con fuentes y reglas de calidad). Es la fuente de verdad.
2. Mira las 2 imágenes JPEG de esta carpeta (son el examen) y confirma que CONTEXTO_EXAMEN.md las refleja bien.
3. Crea la carpeta entregables/.
4. Ejecuta: pip install python-docx python-pptx docx2pdf
5. Responde: "Listo F0", más cualquier discrepancia que veas entre el examen y el contexto.
```

## F1: Análisis del sector e identificación de la empresa (I.1 y I.2)

```
FASE 1. Lee CONTEXTO_EXAMEN.md. Redacta en entregables/01_sector_empresa.md, en español académico:

I.1 Análisis del sector agroexportador peruano (unas 350 palabras):
- Tamaño (US$ 15,300 M en 2026), productos estrella (arándano, palta, uva, cítricos), regiones, mercados (EE. UU., UE, China).
- Tabla "Factores críticos del sector 2026" con columnas Factor | Descripción | Impacto en la empresa. Incluye: El Niño Costero
  (alerta ENFEN, NOAA 63 % "muy fuerte", Proarándanos −4.4 % aunque el área crece 15 %, precedente −24 % en 2023),
  estrés hídrico, mosca de la fruta, logística norte, aranceles EE. UU., exigencias de trazabilidad.
- Cierre: por qué El Niño convierte a la IA en una necesidad estratégica (predecir, anticipar y adaptar).

I.2 Identificación de la empresa: Camposol (unas 300 palabras):
- Perfil: integración vertical, liderazgo en arándano (46.4 M kg, 26 % de La Libertad), China +631 % con la marca Kai Péi Guǒ,
  expansión en Uruguay y Colombia, madurez digital (InnovAcción con Google, Data Center Huawei).
- Propósito (cita textual con fuente), Visión (cita textual con fuente), Misión (formulada por el equipo: decirlo explícitamente).
- Tabla de 4 o 5 Objetivos Estratégicos (OE1...OE5) con Objetivo | Indicador | relación con propósito y visión.
  Deben incluir resiliencia climática, eficiencia hídrica y sostenibilidad, calidad e inocuidad, crecimiento y diversificación
  de mercados, y transformación digital.
- Cita las fuentes como [n] y agrega al final una lista de referencias en formato APA abreviado.

Usa SOLO los datos de CONTEXTO_EXAMEN.md. No inventes cifras. Guarda el archivo y detente con un resumen.
```

**Qué revisar:** que haya misión, visión y objetivos estratégicos, que las cifras tengan fuente y que la misión diga "formulada por el equipo".

## F2: Levantamiento de necesidades y mapeo con la Tabla 1 (I.3 y I.4)

```
FASE 2. Lee CONTEXTO_EXAMEN.md y entregables/01_sector_empresa.md. Redacta entregables/02_necesidades_mapeo.md:

I.3 Levantamiento de necesidades:
- Una línea sobre el método usado (análisis documental del sector, cadena de valor de Camposol: campo, cosecha,
  packing, logística, comercial, corporativo; y escenario El Niño 2026-27).
- Tabla de 7 u 8 necesidades N1...N8: Eslabón | Situación actual (brecha) | Situación deseada | Oportunidad con IA.
  Debe cubrir como mínimo: pronóstico de cosecha incierto por el calor; riego y estrés hídrico/térmico; detección
  tardía de plagas (mosca de la fruta); calidad y defectos en packing; planificación comercial ante precios volátiles y
  oferta reducida; cadena de frío y logística norte; trazabilidad y reportes de sostenibilidad o cumplimiento;
  gestión del conocimiento agronómico y decisiones lentas.

I.4 Mapeo con las características de éxito (Tabla 1):
- Matriz Necesidades (filas N1..N8) x Características (columnas C1..C11): ● impacto alto, ○ impacto medio, vacío si no aplica.
- Debajo, una tabla corta con Necesidad | Característica principal | KPI de la Tabla 1 afectado.
- Párrafo de 80 palabras: qué características son más críticas para Camposol ante El Niño (esperado: Resiliencia,
  Rentabilidad, Sostenibilidad, Excelencia operativa) y comprobación de que entre todas las necesidades se cubren las 11.

Guarda el archivo y detente con un resumen.
```

**Qué revisar:** que la matriz cubra C1 a C11 (las 11 columnas con al menos un ●).

## F3: Selección de tecnologías y priorización (I.5 y I.6). Aquí decide el equipo

```
FASE 3. Lee CONTEXTO_EXAMEN.md y los archivos 01 y 02 de entregables/. Redacta entregables/03_tecnologias_priorizacion.md:

I.5 Selección de tecnologías IA:
- Tabla Necesidad | Tecnología IA | Técnica o modelo concreto | Datos requeridos. Ejemplos: ML tabular (XGBoost/LightGBM)
  y series de tiempo (LSTM / Temporal Fusion Transformer) con datos ENFEN/SENAMHI/NOAA y el histórico 2017 y 2023;
  visión por computadora (YOLOv8) para trampas inteligentes y packing; teledetección Sentinel-2 (NDVI/NDWI) e IoT
  de suelo; optimización (OR-Tools / programación lineal) para asignar mercados y logística; IA generativa (LLM + RAG)
  como asistente agronómico y para reportes de cumplimiento; detección de anomalías en la cadena de frío.

I.6 Priorización:
- Lista de 6 o 7 PROYECTOS CANDIDATOS (P1...P7), con nombre corto y atractivo.
- Criterios y pesos: Impacto 40 %, Costo 20 % (inverso), Tiempo 20 % (inverso), Complejidad 20 % (inversa). Escala 1-5.
  Explica en 1 línea cada criterio.
- Matriz de puntuación con el total ponderado, ordenada de mayor a menor. Justifica cada puntaje en una frase.
- Matriz impacto vs. esfuerzo en texto (cuadrantes: quick wins, estratégicos, etc.).
- Selecciona los 4 MEJORES (máximo 5) para la cartera y verifica que entre ellos cubran las 11 características de la Tabla 1.
  Si falta alguna, ajusta la selección o el alcance y explica el ajuste.

Termina mostrando la tabla de seleccionados y PREGUNTA al equipo si aprueba esos proyectos antes de seguir.
```

**Decidan aquí (1 minuto).** Una cartera sugerida y sólida:
1. **AgroClima-IA:** alerta temprana de El Niño y pronóstico de cosecha y rendimiento (Resiliencia, Agilidad, Rentabilidad).
2. **RiegoSmart:** riego de precisión con IoT, Sentinel-2 y ML contra el estrés hídrico y térmico (Sostenibilidad, Eficiencia).
3. **FitoVision:** detección temprana de plagas y mosca de la fruta con trampas inteligentes y visión artificial (Excelencia operativa, Ética y cumplimiento).
4. **MercadoIA:** pronóstico de precios y demanda con optimización de la asignación de fruta por mercado (Competitividad, Enfoque en el cliente, Rentabilidad).
5. (Opcional) **AgroCopilot:** LLM + RAG para agrónomos y para reportes de trazabilidad y sostenibilidad (Innovación, Modernidad, Ética).

Si aprueban, respondan: "Aprobado, sigue con F4". Si quieren cambiar algo: "Cambia X por Y".

## F4: Formulación de la cartera (I.7 y II): el núcleo del examen

```
FASE 4. Lee CONTEXTO_EXAMEN.md y los archivos 01, 02 y 03. Con los proyectos APROBADOS, redacta entregables/04_cartera.md:

I.7 Formulación de la cartera (unas 150 palabras): cómo se estructuró la cartera. Agrupa los proyectos por horizonte
(H1 quick wins 0-6 meses, H2 6-12 meses, H3 12-18 meses) o por eje (Producir / Proteger / Vender), explica las
sinergias (por ejemplo, el pronóstico de cosecha de AgroClima-IA alimenta a MercadoIA) y nombra la plataforma de datos común.

II. Cartera de Proyectos de IA:
A) Tabla resumen: N.º | Proyecto | Problema que resuelve | Tecnología IA | Características Tabla 1 | Horizonte | Inversión estimada (US$).
B) Una FICHA por proyecto (unas 250 palabras cada una, en formato compacto):
   - Objetivo (1 frase SMART).
   - Problema y necesidad que atiende (N#), con la relación explícita con El Niño.
   - Solución IA: técnica, datos de entrada, salida y usuario final.
   - Alineamiento: qué Objetivo Estratégico (OE#) apoya y cómo contribuye a la visión o propósito de Camposol.
   - Tabla de KPIs: Característica (Tabla 1) | KPI | Línea base (estimada) | Meta | Plazo.
   - Inversión y plazo (ESTIMADOS, con el supuesto en 1 línea). Beneficio esperado y ROI estimado.
   - Riesgos y mitigación (2 riesgos). Incluye un riesgo ético o de sesgo en por lo menos 1 proyecto (característica C11).
C) Hoja de ruta de implementación: tabla tipo Gantt por trimestres (T1 2027 ... T2 2028).
D) Presupuesto total y beneficio agregado (estimados), con el ROI de la cartera.
E) Matriz de cobertura final: Proyectos x C1..C11, que demuestre que se cubren las 11 características.
F) Gobierno de la cartera (3 o 4 líneas): PMO de IA, comité, ética y datos, métricas de seguimiento.

Todas las cifras económicas se rotulan "estimado" y van con su supuesto. Guarda el archivo y detente con un resumen.
```

**Qué revisar:** que cada ficha tenga KPI de la Tabla 1, relación con un OE y con la misión o visión, y que la matriz final cubra las 11 características.

---

## F5: Documento Word final (laptop 1)

```
FASE 5. Genera entregables/Cartera_IA_Camposol_Equipo2.docx con python-docx (o con la skill docx si la tienes),
uniendo 01, 02, 03 y 04 de entregables/ (lee también CONTEXTO_EXAMEN.md).

FORMATO OBLIGATORIO: A4; márgenes de 2.5 cm por los 4 lados; Times New Roman 11 en TODO el documento (incluidos títulos
y tablas; las tablas pueden ir en 10 si hace falta para que entren); interlineado 1.5 en el texto (las tablas pueden ir
en interlineado sencillo); numeración de páginas en el pie.

ESTRUCTURA:
- Carátula: UNMSM, FISI, "Inteligencia Artificial, Examen Final 2026.2, Partes B y C", Prof. David Mauricio,
  título "Cartera de Proyectos de Inteligencia Artificial para CAMPOSOL: Resiliencia ante El Niño Costero 2026-2027",
  Equipo 2, Sector 23 Agroexportación, integrantes: Carrazco Wilson (líder), Ordinola Adrian, Quispe Paolo, Cruz Maycol.
  Lima, diciembre de 2026.
- Resumen ejecutivo (máximo 120 palabras).
- I. Hoja de Ruta (Ruta Metodológica): un diagrama simple de los 7 pasos (tabla de 1 fila o lista numerada),
  seguido de I.1 a I.7.
- II. Cartera de Proyectos de IA.
- III. Conclusiones (4 o 5 viñetas).
- Referencias.
Las tablas deben tener encabezado sombreado y bordes finos.

EXTENSIÓN: entre 5 y 10 páginas SIN contar la carátula. Objetivo: 8 o 9 páginas.
VERIFICA: convierte a PDF con docx2pdf (usa Word) y cuenta las páginas con pypdf (instálalo si falta). Si pasa de 10,
condensa la prosa (no quites tablas clave ni KPIs). Si tiene menos de 5, amplía las fichas. Indica el número final de páginas.
Guarda también el PDF. Detente con un resumen.
```

## F6: Presentación de 10 láminas (laptop 2)

```
FASE 6. Genera entregables/Presentacion_Cartera_IA_Camposol.pptx con python-pptx (o con la skill pptx), a partir de
entregables/04_cartera.md y de los archivos 01-03. EXACTAMENTE 10 láminas, 16:9, diseño limpio y profesional
(paleta verde agro #1B5E20 / #43A047 con acento naranja #F57C00 y fondo claro), poco texto, máximo 5 viñetas por lámina,
tablas o diagramas simples con formas:
 1. Carátula (título, subtítulo El Niño 2026-27, UNMSM/FISI, Equipo 2, integrantes, profesor).
 2. Contexto: El Niño 2026-27 y su impacto en la agroexportación (3 cifras grandes: NOAA 63 %, −4.4 % arándano, −24 % en 2023).
 3. Camposol: propósito, visión, misión y objetivos estratégicos.
 4. Hoja de ruta metodológica: los 7 pasos como diagrama de flechas.
 5. Necesidades y brechas: las principales necesidades, más la matriz con la Tabla 1 resumida.
 6. Selección de tecnologías y priorización (matriz de puntuación o gráfico impacto-esfuerzo).
 7. Cartera: tabla resumen de los proyectos (nombre, tecnología, características, inversión).
 8. Detalle de proyectos: KPI y meta de cada uno (tarjetas, una por proyecto).
 9. Hoja de ruta (Gantt por trimestres), presupuesto y ROI de la cartera.
10. Impacto en las 11 características de éxito y conclusión alineada con la visión de Camposol.
Agrega en las NOTAS DEL ORADOR de cada lámina unas 60-80 palabras de guion (aproximadamente 1 minuto por lámina).
Verifica que tenga 10 láminas y que ningún texto se salga de su caja. Detente con un resumen.
```

## F7: Landing page de la propuesta (laptop 3, opcional)

```
FASE 7. Crea entregables/landing/index.html: una landing page de UN SOLO archivo (HTML + CSS + JS embebidos, sin
dependencias externas y sin imágenes externas; usa SVG o emojis) que presente la "Cartera de IA para Camposol:
Resiliencia ante El Niño". Contenido tomado de entregables/04_cartera.md:
- Hero con titular de impacto y 3 métricas del contexto El Niño.
- Sección "El desafío" (El Niño y sus efectos).
- Tarjetas por proyecto (problema, solución IA, KPI y meta, características de la Tabla 1 como etiquetas). Al hacer clic se
  expande el detalle.
- Línea de tiempo de la hoja de ruta, presupuesto y ROI de la cartera.
- Matriz de cobertura de las 11 características (grilla visual).
- Pie: Equipo 2, UNMSM-FISI, IA 2026.2.
Diseño moderno y responsive, con paleta verde agro y acento naranja. Debe aclarar que es una propuesta académica, no un
sitio oficial de Camposol: NO uses su logo y añade la nota "Propuesta académica, no afiliada a Camposol".
Ábrela con: start entregables/landing/index.html. Detente con un resumen.
```

---

## F8: Control de calidad final y guion de exposición

```
FASE 8. Revisa entregables/ completo contra CONTEXTO_EXAMEN.md y haz un CHECKLIST con ✅/❌:
- Docx: 5-10 páginas, TNR 11, interlineado 1.5, A4, márgenes de 2.5 cm; tiene I.1 a I.7 y II; misión, visión y objetivos;
  entre 3 y 5 proyectos; cada uno con KPI de la Tabla 1, relación con un OE y con la misión o visión; criterios de
  priorización impacto, costo, tiempo y complejidad; se cubren las 11 características; las cifras estimadas están rotuladas;
  hay referencias.
- PPTX: exactamente 10 láminas incluida la carátula, y notas del orador.
- Consistencia: los mismos nombres de proyectos, cifras y presupuesto en docx, pptx y landing.
Corrige automáticamente lo que esté en ❌.
Después crea entregables/08_guion_exposicion.md: reparto de las 10 láminas entre los 4 integrantes (Wilson: 1-3,
Adrian: 4-5, Paolo: 6-8, Maycol: 9-10), con el guion de cada uno y 5 preguntas probables del profesor con su
respuesta corta (por ejemplo: por qué esos pesos de priorización, cómo se mide el ROI, qué datos hay disponibles,
riesgo de sesgo, por qué no otros proyectos).
```

---

## Prompts de rescate

- **Si se cuelga o se pierde el contexto:**
  `Lee CONTEXTO_EXAMEN.md y todo lo que hay en entregables/. Dime qué fases están completas y continúa con la siguiente fase pendiente según GUIA_PASO_A_PASO.md.`
- **Si el Word pasa de 10 páginas:**
  `Condensa el docx a 9 páginas: acorta la prosa de I.1, I.2 y las fichas, y mantén todas las tablas de KPIs y matrices. Vuelve a verificar las páginas.`
- **Si falta tiempo:** prioridad **Word > PPT > Landing**. La landing es un extra y no está en la rúbrica.

## Entrega
El líder (Wilson) sube al Drive: `Cartera_IA_Camposol_Equipo2.docx` (y el PDF), `Presentacion_Cartera_IA_Camposol.pptx`
y, opcionalmente, la carpeta `landing/`.
