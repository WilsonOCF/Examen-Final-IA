# Examen Final IA 2026.2: Cartera de Proyectos de IA para CAMPOSOL

**UNMSM · FISI · Inteligencia Artificial · Prof. David Mauricio · Partes B y C**
**Equipo 2 · Sector 23: Agroexportación**

Integrantes: Carrasco Farroñan, Wilson Oswaldo (líder, 24200008) · Cruz Gavilan, Maycol Manuel (26200336) · Ordinola Moscoso, Adrian Salvador (23200323) · Quispe Arango, Paolo Cesar (23200324)

> **Tema:** Cartera de 4 proyectos de IA para que Camposol sea más exitosa frente al
> **Fenómeno El Niño Costero 2026-2027**, alineada con su propósito ("Trabajamos el campo para mejorar vidas")
> y su visión, y con cobertura de las 11 características de una empresa exitosa (Tabla 1 del examen).

## Entregables (carpeta `entregables/`)

| Archivo | Descripción | Requisito del examen |
|---|---|---|
| [`Cartera_IA_Camposol_Equipo2.docx`](entregables/Cartera_IA_Camposol_Equipo2.docx) | Documento final (editable) | 5-10 págs., Times New Roman 11, interlineado 1.5, A4, márgenes 2.5 cm ✅ (9 págs. + carátula) |
| [`Cartera_IA_Camposol_Equipo2.pdf`](entregables/Cartera_IA_Camposol_Equipo2.pdf) | Documento en PDF | Para leerlo directo en GitHub |
| [`Presentacion_Cartera_IA_Camposol.pptx`](entregables/Presentacion_Cartera_IA_Camposol.pptx) | Presentación con notas del orador | 10 láminas, incluida la carátula ✅ |
| [`guion_exposicion.md`](entregables/guion_exposicion.md) | Reparto de láminas y preguntas probables del profesor | Parte C (exposición de 10 min) |
| [`landing/index.html`](entregables/landing/index.html) | Landing page de la propuesta (descargar y abrir en el navegador) | Extra |

## La cartera

| # | Proyecto | Qué resuelve | Tecnología | Horizonte |
|---|---|---|---|---|
| P1 | **AgroClima-IA** | Alerta temprana de El Niño y pronóstico de cosecha | LightGBM + Temporal Fusion Transformer | H1 |
| P2 | **RiegoSmart** | Riego de precisión contra el estrés hídrico y térmico | IoT + Sentinel-2 (NDVI/NDWI) + XGBoost | H2 |
| P3 | **FitoVision** | Mosca de la fruta, plagas y calidad en packing | YOLOv8 + drones | H1-H3 |
| P4 | **MercadoIA** | Pronóstico de precios y asignación óptima de mercados | TFT + OR-Tools (MILP) | H2 |
| — | **AgroData Hub** | Plataforma de datos común y MLOps | Lakehouse en la nube + borde | H1 |

Inversión estimada: **US$ 2.3 M** · Beneficio en régimen: **US$ 5.5 M/año** · ROI a 3 años: **~348 %** (cifras estimadas).

## Estructura del repositorio

```
├── entregables/      ← lo que se presenta y se sube al Drive
├── examen/           ← fotos del enunciado del examen (páginas 1 y 2)
├── docs/
│   ├── CONTEXTO_EXAMEN.md    ← requisitos, Tabla 1, datos investigados con fuentes
│   └── GUIA_PASO_A_PASO.md   ← prompts por fases para trabajar con un agente de IA
└── scripts/          ← generadores de los entregables
    ├── content.py        ← TODO el contenido (proyectos, KPIs, cifras): se edita aquí
    ├── build_docx.py     ← genera el Word
    ├── build_pptx.py     ← genera el PPT
    ├── build_landing.py  ← genera la landing
    └── build_all.py      ← regenera todo
```

## Cómo editar y regenerar

1. Cambia el contenido en `scripts/content.py`. Una sola fuente mantiene consistentes el Word, el PPT y la landing.
2. Instala las dependencias y ejecuta (con los archivos de `entregables/` cerrados):
   ```bash
   pip install python-docx python-pptx
   python scripts/build_all.py
   ```
3. `git add . && git commit -m "describe el cambio" && git push`

> Si alguien edita el `.docx` o el `.pptx` a mano, avise al grupo, porque regenerar con los scripts sobrescribe esos cambios.

## Fuentes principales
Proarándanos / Agraria.pe (2026), Bloomberg (mar-2026), Portal Frutícola (2026), Reporte de Sostenibilidad Camposol (2021),
El Comercio / CIEN-ADEX (2026). La lista completa está en `docs/CONTEXTO_EXAMEN.md` y en las referencias del documento.

*Propuesta académica, no afiliada a Camposol.*
