# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = os.path.join(os.path.dirname(__file__), "..", "entregables", "landing", "index.html")
e = html.escape
codes = [c for c, _ in CARACT]
colors = ["#F57C00", "#43A047", "#1B5E20", "#00695C"]
icons = ["🌡️", "💧", "🔬", "📈"]

cards = ""
for i, p in enumerate(PROYECTOS):
    kp = "".join(f"<tr><td>{e(k[0])}</td><td>{e(k[1])}</td><td>{e(k[2])}</td><td><b>{e(k[3])}</b></td></tr>" for k in p["kpis"])
    tags = "".join(f'<span class="tag">{c} {dict(CARACT)[c]}</span>' for c in p["caracts"])
    cards += f"""
<article class="card" style="--c:{colors[i]}" onclick="this.classList.toggle('open')">
  <div class="ch"><span class="ic">{icons[i]}</span><div><h3>{e(p['nombre'])}</h3><p>{e(p['sub'])}</p></div><span class="hz">{p['horizonte']}</span></div>
  <div class="tags">{tags}</div>
  <div class="meta"><span>{e(p['tecnologia'])}</span><span>{usd(p['inversion'])} · ROI ≈ {roi_anual(p)*100:.0f} %</span></div>
  <div class="more">
    <p><b>Objetivo:</b> {e(p['objetivo'])}</p>
    <p><b>Problema:</b> {e(p['problema'])}</p>
    <p><b>Solución IA:</b> {e(p['solucion'])}</p>
    <p><b>Alineamiento:</b> {e(p['alineamiento'])}</p>
    <table><tr><th>Característica</th><th>KPI</th><th>Base</th><th>Meta</th></tr>{kp}</table>
    <p class="small">Cifras estimadas por el equipo. Supuesto: {e(p['supuesto'])}</p>
  </div>
  <div class="hint">Clic para ver el detalle ▾</div>
</article>"""

gantt = "".join(
    f"<div class='gl'>{e(g)}</div>" + "".join(f"<div class='gc{' on' if x else ''}'></div>" for x in v) for g, v in GANTT)
cov_head = "".join(f"<th title='{n}'>{c}</th>" for c, n in CARACT)
cov = "".join(f"<tr><td>{e(k)}</td>" + "".join(f"<td class='d{v.get(c,0)}'>{ {2:'●',1:'○'}.get(v.get(c,0),'') }</td>" for c in codes) + "</tr>"
              for k, v in COBERTURA.items())
legend = " · ".join(f"{c} {n}" for c, n in CARACT)

page = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cartera de IA para Camposol · Resiliencia ante El Niño</title>
<style>
:root{{--dg:#1B5E20;--g:#43A047;--or:#F57C00;--lg:#E8F5E9;--tx:#263238}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:system-ui,Segoe UI,Roboto,sans-serif;color:var(--tx);line-height:1.55;background:#FAFBF9}}
.wrap{{max-width:1150px;margin:auto;padding:0 22px}}
nav{{position:sticky;top:0;background:rgba(27,94,32,.96);color:#fff;z-index:9}}nav .wrap{{display:flex;justify-content:space-between;align-items:center;height:56px}}
nav a{{color:#fff;text-decoration:none;margin-left:18px;font-size:.92rem;opacity:.9}}nav b{{letter-spacing:.5px}}
.hero{{background:linear-gradient(135deg,#1B5E20 0%,#2E7D32 55%,#F57C00 140%);color:#fff;padding:80px 0 70px}}
.hero h1{{font-size:clamp(2rem,4.5vw,3.3rem);line-height:1.12;max-width:850px}}.hero p.lead{{font-size:1.2rem;opacity:.92;margin:18px 0 34px;max-width:760px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}}
.stat{{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.25);border-radius:16px;padding:20px}}
.stat b{{display:block;font-size:2.4rem;color:#FFCC80}}.stat span{{font-size:.95rem}}
section{{padding:64px 0}}h2{{font-size:2rem;color:var(--dg);margin-bottom:8px}}.sub{{color:#607D8B;margin-bottom:28px}}
.prob{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.pb{{background:#fff;border-left:5px solid var(--or);border-radius:10px;padding:18px;box-shadow:0 2px 10px rgba(0,0,0,.05)}}
.pb h4{{color:var(--dg);margin-bottom:6px}}
.id{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}.idc{{background:var(--lg);border-radius:14px;padding:22px}}
.idc h4{{color:var(--g);text-transform:uppercase;font-size:.8rem;letter-spacing:1px}}.idc p{{font-size:1.05rem;margin-top:6px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(480px,1fr));gap:20px}}
@media(max-width:560px){{.cards{{grid-template-columns:1fr}}}}
.card{{background:#fff;border-radius:16px;border-top:6px solid var(--c);padding:22px;box-shadow:0 4px 18px rgba(0,0,0,.07);cursor:pointer;transition:.2s}}
.card:hover{{transform:translateY(-3px);box-shadow:0 8px 26px rgba(0,0,0,.1)}}
.ch{{display:flex;gap:14px;align-items:flex-start}}.ic{{font-size:2rem}}.ch h3{{color:var(--c);font-size:1.35rem}}.ch p{{color:#546E7A}}
.hz{{margin-left:auto;background:var(--c);color:#fff;border-radius:20px;padding:3px 12px;font-size:.8rem;font-weight:700;white-space:nowrap}}
.tags{{margin:14px 0 8px}}.tag{{display:inline-block;background:var(--lg);color:var(--dg);border-radius:12px;padding:2px 10px;font-size:.78rem;margin:3px 4px 0 0}}
.meta{{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;font-size:.88rem;color:#455A64;font-weight:600}}
.more{{max-height:0;overflow:hidden;transition:max-height .4s}}.card.open .more{{max-height:1200px;margin-top:14px}}
.more p{{margin:8px 0;font-size:.93rem}}.more table{{width:100%;border-collapse:collapse;font-size:.85rem;margin:10px 0}}
.more th{{background:var(--dg);color:#fff;padding:6px;text-align:left}}.more td{{border-bottom:1px solid #eee;padding:6px}}
.small{{font-size:.8rem!important;color:#78909C}}.hint{{text-align:right;font-size:.8rem;color:var(--c);margin-top:8px}}.card.open .hint{{display:none}}
.plat{{margin-top:20px;background:var(--dg);color:#fff;border-radius:14px;padding:20px 24px}}
.gantt{{display:grid;grid-template-columns:minmax(200px,2.3fr) repeat(6,1fr);gap:6px;align-items:center;overflow-x:auto}}
.gh{{background:var(--dg);color:#fff;text-align:center;border-radius:6px;padding:6px;font-weight:700;font-size:.85rem}}
.gl{{font-size:.92rem}}.gc{{height:26px;border-radius:6px;background:#ECEFF1}}.gc.on{{background:linear-gradient(90deg,var(--g),var(--or))}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-top:28px}}
.k{{background:#fff;border-radius:14px;padding:20px;text-align:center;box-shadow:0 2px 12px rgba(0,0,0,.06)}}.k b{{font-size:1.9rem;color:var(--or);display:block}}
.cov{{overflow-x:auto}}.cov table{{border-collapse:collapse;width:100%;background:#fff;border-radius:12px;overflow:hidden}}
.cov th{{background:var(--dg);color:#fff;padding:9px}}.cov td{{text-align:center;padding:9px;border-bottom:1px solid #eee;font-size:1.1rem}}
.cov td:first-child{{text-align:left;font-weight:600;font-size:.92rem}}.d2{{color:var(--dg);background:#C8E6C9}}.d1{{color:var(--g);background:#F1F8E9}}
.legend{{font-size:.82rem;color:#607D8B;margin-top:10px}}
footer{{background:#102A12;color:#C8E6C9;padding:30px 0;font-size:.9rem}}footer .note{{color:#FFCC80;margin-top:6px}}
</style></head><body>
<nav><div class="wrap"><b>🌱 Cartera IA · Camposol</b><div><a href="#desafio">Desafío</a><a href="#proyectos">Proyectos</a><a href="#ruta">Hoja de ruta</a><a href="#impacto">Impacto</a></div></div></nav>
<header class="hero"><div class="wrap">
<h1>De reaccionar a anticipar: IA para que Camposol resista El Niño 2026-2027</h1>
<p class="lead">Cartera de 4 proyectos de inteligencia artificial alineados con el propósito “Trabajamos el campo para mejorar vidas”, que cubren las 11 características de una empresa exitosa.</p>
<div class="stats"><div class="stat"><b>63 %</b><span>probabilidad de un El Niño “muy fuerte” (NOAA)</span></div>
<div class="stat"><b>−4.4 %</b><span>proyección de exportación de arándano 2026-27 (Proarándanos)</span></div>
<div class="stat"><b>{usd(INV_TOTAL)}</b><span>inversión estimada en 18 meses</span></div>
<div class="stat"><b>{ROI_3A*100:.0f} %</b><span>ROI estimado a 3 años</span></div></div>
</div></header>

<section id="desafio"><div class="wrap"><h2>El desafío</h2><p class="sub">El Niño Costero amenaza al principal exportador de arándano del Perú</p>
<div class="prob">{''.join(f'<div class="pb"><h4>{e(f[0])}</h4><p>{e(f[1])}</p></div>' for f in FACTORES)}</div>
<div class="id" style="margin-top:28px"><div class="idc"><h4>Propósito</h4><p>{e(PROPOSITO)}</p></div><div class="idc"><h4>Visión</h4><p>{e(VISION)}</p></div></div>
</div></section>

<section id="proyectos" style="background:#F1F8E9"><div class="wrap"><h2>La cartera de proyectos</h2><p class="sub">Priorizados por impacto (40 %), costo, tiempo y complejidad (20 % c/u). Haz clic en cada tarjeta.</p>
<div class="cards">{cards}</div>
<div class="plat"><b>Plataforma común: {e(PLATAFORMA['nombre'])}</b>: {e(PLATAFORMA['desc'])} · {usd(PLATAFORMA['inversion'])}</div>
</div></section>

<section id="ruta"><div class="wrap"><h2>Hoja de ruta 2027-2028</h2><p class="sub">H1 urgente por El Niño → H2 optimización → H3 escalamiento regional</p>
<div class="gantt"><div></div>{''.join(f'<div class="gh">{t}</div>' for t in TRIMESTRES)}{gantt}</div>
<div class="kpis"><div class="k"><b>{usd(INV_TOTAL)}</b>Inversión total (est.)</div><div class="k"><b>{usd(BEN_ANUAL)}</b>Beneficio anual en régimen (est.)</div>
<div class="k"><b>{ROI_3A*100:.0f} %</b>ROI a 3 años (est.)</div><div class="k"><b>~14 meses</b>Recuperación de la inversión</div></div>
</div></section>

<section id="impacto" style="background:#F1F8E9"><div class="wrap"><h2>Impacto en las 11 características de éxito</h2><p class="sub">● impacto alto · ○ impacto medio</p>
<div class="cov"><table><tr><th>Proyecto</th>{cov_head}</tr>{cov}</table></div><p class="legend">{e(legend)}</p>
</div></section>

<footer><div class="wrap">Equipo 2 · {e(' · '.join(INTEGRANTES))}<br>UNMSM · FISI · Inteligencia Artificial 2026.2 · Prof. David Mauricio
<div class="note">Propuesta académica, no afiliada a Camposol. Las cifras económicas son estimaciones del equipo.</div></div></footer>
</body></html>"""

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(page)
print("OK", os.path.abspath(OUT))
