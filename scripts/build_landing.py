# -*- coding: utf-8 -*-
"""Genera la landing interactiva (un solo HTML) desde content.py: python scripts/build_landing.py"""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = os.path.join(os.path.dirname(__file__), "..", "entregables", "landing", "index.html")

DATA = {
    "caract": CARACT,
    "candidatos": [{"id": c[0], "nombre": c[1].split(" (")[0], "desc": c[1].split(" (")[1].rstrip(")") if " (" in c[1] else "",
                    "I": c[2], "C": c[3], "T": c[4], "X": c[5], "just": c[6]} for c in CANDIDATOS],
    "proyectos": PROYECTOS,
    "plataforma": PLATAFORMA,
    "cobertura": COBERTURA,
    "trimestres": TRIMESTRES,
    "gantt": GANTT,
    "necesidades": NECESIDADES,
    "objetivos": OBJETIVOS,
    "inv": INV_TOTAL, "opex": OPEX_ANUAL, "ben": BEN_ANUAL, "rampa": [1_500_000, 4_500_000, 5_500_000],
    "integrantes": INTEGRANTES_DET,
    "proposito": PROPOSITO, "vision": VISION, "mision": MISION,
    "refs": REFERENCIAS,
}

TEMPLATE = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cartera de IA · Camposol frente a El Niño</title>
<meta name="description" content="Cartera de cuatro proyectos de inteligencia artificial para la resiliencia de Camposol ante El Niño Costero 2026-2027.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --ink:#0E2219; --ink2:#2B3D33; --mute:#5E6E64; --line:#DCD8CC;
  --paper:#F5F2EA; --card:#FFFFFF; --forest:#123B2A; --leaf:#2F7D4F; --leaf2:#E3EFE6;
  --heat:#E2552D; --heat2:#FBE6DE; --berry:#3D4FA3; --gold:#C99A2E;
  --r:14px; --sh:0 1px 2px rgba(14,34,25,.06),0 8px 24px rgba(14,34,25,.06);
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:Inter,system-ui,sans-serif;background:var(--paper);color:var(--ink);line-height:1.55;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:Fraunces,Georgia,serif;font-weight:600;letter-spacing:-.01em;line-height:1.12}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
section{padding:88px 0}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--leaf)}
.sec-h{max-width:720px;margin-bottom:40px}
.sec-h h2{font-size:clamp(28px,4vw,40px);margin:10px 0 12px}
.sec-h p{color:var(--mute);font-size:17px}

/* nav */
nav{position:sticky;top:0;z-index:20;background:rgba(245,242,234,.85);backdrop-filter:blur(10px);border-bottom:1px solid transparent;transition:border-color .2s}
nav.scrolled{border-color:var(--line)}
nav .wrap{display:flex;align-items:center;justify-content:space-between;height:60px}
.brand{font-family:Fraunces,serif;font-weight:700;font-size:18px;text-decoration:none;display:flex;gap:8px;align-items:center}
.brand i{width:10px;height:10px;border-radius:50%;background:var(--heat);display:inline-block;box-shadow:0 0 0 4px var(--heat2)}
nav ul{display:flex;gap:26px;list-style:none;font-size:14px;font-weight:500}
nav ul a{text-decoration:none;color:var(--ink2)} nav ul a:hover{color:var(--leaf)}

/* hero */
.hero{background:radial-gradient(1200px 500px at 85% -10%,rgba(226,85,45,.35),transparent 60%),linear-gradient(160deg,#0B2318 0%,#123B2A 60%,#174A33 100%);color:#F3F1EA;padding:96px 0 80px;position:relative;overflow:hidden}
.hero .wrap{position:relative;z-index:1}
.pill{display:inline-flex;gap:8px;align-items:center;font-size:13px;font-weight:500;padding:6px 12px;border-radius:99px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14)}
.pill b{color:#FFB59C}
.pill{flex-wrap:wrap;max-width:100%}
html,body{overflow-x:hidden;max-width:100%}
@supports (overflow:clip){html,body{overflow-x:clip}}
.hero h1{font-size:clamp(36px,6vw,66px);max-width:880px;margin:22px 0 18px}
.hero h1 em{font-style:italic;color:#FFB59C}
.hero p.lead{font-size:clamp(16px,2vw,19px);max-width:640px;color:rgba(243,241,234,.78)}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;margin-top:56px;background:rgba(255,255,255,.12);border-radius:var(--r);overflow:hidden}
.kpi{background:rgba(11,35,24,.75);padding:22px 22px}
.kpi .v{font-family:Fraunces,serif;font-size:clamp(28px,3.4vw,40px);font-weight:600}
.kpi .l{font-size:13px;color:rgba(243,241,234,.65);margin-top:2px}
.cta{display:flex;gap:12px;margin-top:34px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:10px;font-weight:600;font-size:15px;text-decoration:none;border:1px solid transparent;cursor:pointer;transition:transform .15s,background .15s}
.btn:hover{transform:translateY(-1px)}
.btn.primary{background:#F3F1EA;color:var(--forest)}
.btn.ghost{border-color:rgba(255,255,255,.3);color:#F3F1EA}
.waves{position:absolute;right:-80px;bottom:-60px;width:620px;opacity:.18;z-index:0}

/* context */
.ctx{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.stat{background:var(--card);border-radius:var(--r);padding:24px;box-shadow:var(--sh);border-top:3px solid var(--heat)}
.stat .v{font-family:Fraunces,serif;font-size:38px;font-weight:600;color:var(--heat)}
.stat p{font-size:14px;color:var(--ink2);margin-top:6px}
.stat small{display:block;margin-top:10px;font-size:12px;color:var(--mute)}
.quote{margin-top:28px;padding:22px 26px;border-left:3px solid var(--leaf);background:var(--leaf2);border-radius:0 var(--r) var(--r) 0;font-family:Fraunces,serif;font-size:20px;color:var(--forest)}

/* method */
.steps{display:grid;grid-template-columns:repeat(7,1fr);gap:10px;counter-reset:s}
.step{position:relative;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 14px;cursor:pointer;transition:all .2s;min-height:118px}
.step:hover,.step.on{border-color:var(--leaf);box-shadow:var(--sh);transform:translateY(-2px)}
.step .n{font-family:Fraunces,serif;font-size:26px;color:var(--leaf);font-weight:600}
.step h4{font-size:13.5px;font-weight:600;margin-top:4px;line-height:1.3}
.step-detail{margin-top:16px;background:var(--card);border-radius:var(--r);padding:22px 26px;box-shadow:var(--sh);min-height:88px;color:var(--ink2)}
.step-detail b{color:var(--forest)}

/* projects */
.ptabs{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}
.ptab{flex:1;min-width:200px;text-align:left;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;cursor:pointer;font:inherit;color:inherit;transition:all .2s;position:relative;overflow:hidden}
.ptab::before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--c)}
.ptab .id{font-size:12px;font-weight:600;color:var(--c);letter-spacing:.06em}
.ptab .nm{font-family:Fraunces,serif;font-size:20px;font-weight:600;margin:2px 0}
.ptab .sb{font-size:13px;color:var(--mute);line-height:1.35}
.ptab.on{border-color:var(--c);box-shadow:var(--sh);background:linear-gradient(0deg,var(--card),var(--card)),var(--card)}
.pdetail{background:var(--card);border-radius:18px;box-shadow:var(--sh);padding:32px;display:grid;grid-template-columns:1.35fr 1fr;gap:32px;animation:fade .35s ease}
@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.pdetail>div,.sim>div,.roi>div{min-width:0}
.pdetail h3{font-size:28px}
.pdetail .tech{display:inline-block;margin:10px 0 18px;font-size:13px;font-weight:600;padding:5px 10px;border-radius:8px;background:var(--leaf2);color:var(--forest)}
.blk{margin-bottom:14px} .blk b{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute);margin-bottom:3px}
.blk p{font-size:15px;color:var(--ink2)}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 18px}
.tag{font-size:12px;padding:4px 9px;border-radius:99px;border:1px solid var(--line);color:var(--ink2)}
.tag.hi{background:var(--forest);color:#fff;border-color:var(--forest)}
.money{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:18px}
.money div{background:var(--paper);border-radius:10px;padding:12px}
.money .v{font-family:Fraunces,serif;font-size:19px;font-weight:600;white-space:nowrap}
.money .l{font-size:12px;color:var(--mute)}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th{text-align:left;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--mute);font-weight:600;padding:8px 6px;border-bottom:1px solid var(--line)}
td{padding:9px 6px;border-bottom:1px solid #EEEBE3;vertical-align:top}
td.meta{font-weight:700;color:var(--leaf)}
.note{font-size:12px;color:var(--mute);margin-top:10px}

/* simulator */
.sim{display:grid;grid-template-columns:340px 1fr;gap:24px}
.panel{background:var(--card);border-radius:18px;box-shadow:var(--sh);padding:26px}
.sl{margin-bottom:20px}
.sl label{display:flex;justify-content:space-between;font-size:14px;font-weight:600;margin-bottom:8px}
.sl label span{font-family:Fraunces,serif;color:var(--leaf);font-size:17px}
.sl small{display:block;font-size:12px;color:var(--mute);margin-top:4px}
input[type=range]{width:100%;accent-color:var(--leaf);height:4px}
.presets{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}
.presets button{font:inherit;font-size:12px;padding:6px 10px;border-radius:8px;border:1px solid var(--line);background:var(--paper);cursor:pointer}
.presets button:hover{border-color:var(--leaf)}
.bars{display:flex;flex-direction:column;gap:10px}
.bar{display:grid;grid-template-columns:170px 1fr 56px;gap:12px;align-items:center;transition:transform .4s}
.bar .nm{font-size:14px;font-weight:600}
.bar .nm small{display:block;font-weight:400;color:var(--mute);font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar .nm{min-width:0}
.track{height:30px;background:#EFECE4;border-radius:8px;position:relative;overflow:hidden}
.fill{height:100%;border-radius:8px;background:#B9C4BC;transition:width .45s cubic-bezier(.2,.7,.2,1),background .3s}
.bar.sel .fill{background:linear-gradient(90deg,var(--leaf),#3E9A63)}
.bar .sc{font-family:Fraunces,serif;font-weight:600;font-size:18px;text-align:right}
.verdict{margin-top:20px;padding:16px 18px;border-radius:12px;font-size:14.5px;font-weight:500}
.verdict.ok{background:var(--leaf2);color:var(--forest)}
.verdict.chg{background:var(--heat2);color:#8A2E12}
.robust{margin-top:12px;font-size:13px;color:var(--mute)}

/* coverage */
.cov{background:var(--card);border-radius:18px;box-shadow:var(--sh);padding:26px;overflow-x:auto}
.grid{display:grid;grid-template-columns:150px repeat(11,minmax(52px,1fr));gap:4px;min-width:760px}
.gh{font-size:11px;font-weight:600;color:var(--mute);text-align:center;padding:6px 2px;line-height:1.2;cursor:default}
.gh.hl{color:var(--forest)}
.gr{font-size:13px;font-weight:600;display:flex;align-items:center;cursor:pointer;padding-left:4px;border-radius:6px}
.gr:hover{background:var(--paper)}
.cell{height:40px;border-radius:7px;background:#F1EEE6;transition:all .2s;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:600;color:#fff}
.cell.l1{background:#9CC5A9} .cell.l2{background:var(--leaf)}
.grid.focus .cell{opacity:.18} .grid.focus .cell.f{opacity:1}
.gfoot{display:grid;grid-template-columns:150px repeat(11,minmax(52px,1fr));gap:4px;margin-top:6px;min-width:760px}
.gfoot div{text-align:center;font-size:12px;color:var(--leaf);font-weight:700}
.gridM{display:none}
.legend{display:flex;gap:18px;font-size:13px;color:var(--mute);margin-top:16px;flex-wrap:wrap}
.legend i{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:6px}

/* gantt */
.gantt{background:var(--card);border-radius:18px;box-shadow:var(--sh);padding:26px;overflow-x:auto}
.gg{display:grid;grid-template-columns:280px repeat(6,1fr);gap:6px 4px;min-width:700px;align-items:center}
.gg .q{font-size:12px;font-weight:600;color:var(--mute);text-align:center}
.gg .t{font-size:14px;font-weight:500}
.gg .b{height:22px;border-radius:6px}
.gg .b.on{background:var(--c,var(--leaf))}
.hz{display:flex;gap:10px;margin-top:18px;flex-wrap:wrap}
.hz div{flex:1;min-width:220px;background:var(--paper);border-radius:12px;padding:14px 16px;font-size:14px}
.hz b{font-family:Fraunces,serif;font-size:18px;display:block}

/* roi */
.roi{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:stretch}
.roi .big{font-family:Fraunces,serif;font-size:64px;font-weight:600;color:var(--leaf);line-height:1}
.chart{display:flex;align-items:flex-end;gap:16px;height:200px;padding-top:10px}
.col{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;height:100%;justify-content:flex-end}
.col .bb{width:100%;border-radius:8px 8px 0 0;background:var(--leaf);transition:height .45s cubic-bezier(.2,.7,.2,1)}
.col .bb.neg{background:var(--heat)}
.col span{font-size:12px;color:var(--mute)}
.col strong{font-size:13px}

/* team / footer */
.team{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.mem{background:var(--card);border-radius:var(--r);padding:20px;box-shadow:var(--sh);display:flex;gap:12px;align-items:center}
.av{flex-shrink:0;width:44px;height:44px;border-radius:50%;background:var(--forest);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-family:Fraunces,serif}
.mem b{display:block;font-size:15px} .mem small{color:var(--mute)}
footer{background:var(--ink);color:rgba(243,241,234,.7);padding:48px 0;font-size:13px}
footer h4{color:#F3F1EA;font-family:Fraunces,serif;font-size:18px;margin-bottom:12px}
footer ol{padding-left:18px;columns:2;column-gap:32px}
footer li{margin-bottom:6px;break-inside:avoid;word-break:break-word}
.disc{margin-top:24px;padding-top:18px;border-top:1px solid rgba(255,255,255,.1)}
.reveal{opacity:0;transform:translateY(14px);transition:opacity .6s ease,transform .6s ease}
.reveal.in{opacity:1;transform:none}

@media (max-width:900px){
  nav ul{display:none}
  .kpis,.ctx{grid-template-columns:repeat(2,1fr)}
  .steps{grid-template-columns:repeat(2,1fr)}
  .pdetail,.sim,.roi{grid-template-columns:1fr}
  .team{grid-template-columns:repeat(2,1fr)}
  .bar{grid-template-columns:120px 1fr 48px}
  footer ol{columns:1}
  section{padding:64px 0}
}

@media (max-width:640px){
  .wrap{padding:0 18px}
  section{padding:56px 0}
  .hero{padding:64px 0 56px}
  .hero h1{font-size:34px}
  .cta .btn{flex:1;justify-content:center}
  .kpis{margin-top:36px}
  .kpi{padding:16px}
  .kpi .v{font-size:24px;white-space:nowrap}
  .kpi .l{font-size:12px}
  .sec-h{margin-bottom:28px}
  .sec-h p{font-size:15.5px}
  .ctx{grid-template-columns:1fr 1fr;gap:12px}
  .stat{padding:18px 16px}
  .stat .v{font-size:28px;white-space:nowrap}
  .stat p{font-size:13px}
  .quote{font-size:17px;padding:18px 20px}
  .step{min-height:0;padding:14px 12px}
  .step:hover,.step.on{transform:none}
  .ptabs{flex-direction:column}
  .ptab{min-width:0;padding:14px 16px}
  .ptab .nm{font-size:18px}
  .pdetail{padding:20px 18px;gap:18px;border-radius:14px}
  .pdetail h3{font-size:24px}
  .money{gap:8px}
  .money div{padding:10px 8px}
  .money .v{font-size:15px}
  .tag{font-size:11.5px}
  table{font-size:13px}
  .panel{padding:20px 18px}
  .bar{grid-template-columns:104px 1fr 42px;gap:8px}
  .bar .sc{font-size:16px}
  .cov{padding:18px 14px;overflow:visible}
  .grid,.gfoot{display:none}
  .gridM{display:grid;grid-template-columns:minmax(0,1fr) repeat(5,38px);gap:4px}
  .gridM .gh{font-size:10.5px;padding:4px 0}
  .gridM .gr{font-size:12.5px;font-weight:500;cursor:default;padding-left:0}
  .gridM .cell{height:30px;border-radius:6px}
  .gantt{padding:18px 14px;overflow:visible}
  .gg{min-width:0;grid-template-columns:minmax(0,1fr) repeat(6,26px);gap:6px 3px}
  .gg .t{font-size:12.5px;line-height:1.25}
  .gg .q{font-size:8.5px;white-space:nowrap;letter-spacing:-.02em}
  .gg .b{height:16px;border-radius:4px}
  .roi .big{font-size:48px}
  .chart{height:170px;gap:10px}
  .team{grid-template-columns:1fr}
  footer ol{padding-left:16px}
}
@media (hover:none){.btn:hover,.step:hover{transform:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}.reveal{opacity:1;transform:none}}
</style>
</head>
<body>

<nav id="nav"><div class="wrap">
  <a class="brand" href="#top"><i></i>Cartera IA · Camposol</a>
  <ul>
    <li><a href="#contexto">Contexto</a></li>
    <li><a href="#metodo">Método</a></li>
    <li><a href="#cartera">Cartera</a></li>
    <li><a href="#simulador">Simulador</a></li>
    <li><a href="#cobertura">Cobertura</a></li>
    <li><a href="#retorno">Retorno</a></li>
  </ul>
</div></nav>

<header class="hero" id="top">
  <svg class="waves" viewBox="0 0 600 400" fill="none" stroke="#FFB59C" stroke-width="1.5">
    <path d="M0 300 C100 250 200 350 300 300 S500 250 600 300"/><path d="M0 260 C100 210 200 310 300 260 S500 210 600 260"/>
    <path d="M0 220 C100 170 200 270 300 220 S500 170 600 220"/><path d="M0 180 C100 130 200 230 300 180 S500 130 600 180"/>
    <path d="M0 140 C100 90 200 190 300 140 S500 90 600 140"/><path d="M0 100 C100 50 200 150 300 100 S500 50 600 100"/>
  </svg>
  <div class="wrap">
    <span class="pill">🌡️ Alerta El Niño Costero activa · NOAA: <b>63 %</b> de probabilidad de evento “muy fuerte”</span>
    <h1>Del campo que reacciona al campo que <em>anticipa</em>.</h1>
    <p class="lead">Cartera de cuatro proyectos de inteligencia artificial para que Camposol proteja su cosecha, su agua y sus mercados frente a El Niño Costero 2026-2027.</p>
    <div class="cta">
      <a class="btn primary" href="#cartera">Ver la cartera →</a>
      <a class="btn ghost" href="#simulador">Probar el simulador</a>
    </div>
    <div class="kpis">
      <div class="kpi"><div class="v" data-count="4">4</div><div class="l">proyectos de IA priorizados</div></div>
      <div class="kpi"><div class="v" id="k-inv"></div><div class="l">inversión estimada (18 meses)</div></div>
      <div class="kpi"><div class="v" id="k-ben"></div><div class="l">beneficio anual en régimen</div></div>
      <div class="kpi"><div class="v" id="k-roi"></div><div class="l">ROI estimado a 3 años</div></div>
    </div>
  </div>
</header>

<section id="contexto"><div class="wrap">
  <div class="sec-h reveal"><span class="eyebrow">01 · El problema</span>
    <h2>El Niño ya está cambiando las reglas del agro</h2>
    <p>El sector no compite solo por volumen: compite por su capacidad de predecir, anticipar y adaptarse al clima.</p></div>
  <div class="ctx">
    <div class="stat reveal"><div class="v">63 %</div><p>probabilidad de que El Niño sea “muy fuerte” entre noviembre y enero</p><small>NOAA · alerta ENFEN desde feb-2026</small></div>
    <div class="stat reveal"><div class="v">−4.4 %</div><p>proyección de exportación de arándano 2026-27, aunque el área creció 15 %</p><small>Proarándanos, oct-2026</small></div>
    <div class="stat reveal"><div class="v">−24 %</div><p>caída de exportaciones de arándano con El Niño 2023</p><small>Precedente campaña 2023-24</small></div>
    <div class="stat reveal"><div class="v">26 %</div><p>de las exportaciones de arándano de La Libertad son de Camposol</p><small>46.4 M kg, campaña 2025/26</small></div>
  </div>
  <div class="quote reveal">Propósito de Camposol: “Trabajamos el campo para mejorar vidas”. La cartera busca que la tecnología proteja ese propósito cuando el clima no da tregua.</div>
</div></section>

<section id="metodo" style="background:#EFEBE1"><div class="wrap">
  <div class="sec-h reveal"><span class="eyebrow">02 · Ruta metodológica</span>
    <h2>Siete pasos, de la evidencia a la cartera</h2>
    <p>Cada paso alimenta al siguiente. Haz clic en un paso para ver qué se obtuvo.</p></div>
  <div class="steps reveal" id="steps"></div>
  <div class="step-detail reveal" id="stepDetail"></div>
</div></section>

<section id="cartera"><div class="wrap">
  <div class="sec-h reveal"><span class="eyebrow">03 · La cartera</span>
    <h2>Cuatro proyectos, una plataforma común</h2>
    <p>Todos comparten <b>Camposol AgroData Hub</b> (lakehouse en la nube, procesamiento en el borde y MLOps). Elige un proyecto para ver su ficha.</p></div>
  <div class="ptabs reveal" id="ptabs"></div>
  <div id="pdetail"></div>
</div></section>

<section id="simulador" style="background:#EFEBE1"><div class="wrap">
  <div class="sec-h reveal"><span class="eyebrow">04 · Priorización interactiva</span>
    <h2>¿Y si los criterios pesaran distinto?</h2>
    <p>Mueve los pesos de la matriz de priorización. Los siete candidatos se reordenan en tiempo real y los cuatro primeros forman la cartera.</p></div>
  <div class="sim reveal">
    <div class="panel">
      <div id="sliders"></div>
      <div class="presets">
        <button data-p="40,20,20,20">Base (40/20/20/20)</button>
        <button data-p="25,25,25,25">Iguales</button>
        <button data-p="30,40,15,15">Austero</button>
        <button data-p="30,15,40,15">Urgente</button>
      </div>
    </div>
    <div class="panel">
      <div class="bars" id="bars"></div>
      <div class="verdict" id="verdict"></div>
      <div class="robust" id="robust"></div>
    </div>
  </div>
</div></section>

<section id="cobertura"><div class="wrap">
  <div class="sec-h reveal"><span class="eyebrow">05 · Características de éxito</span>
    <h2>Las 11 características, cubiertas</h2>
    <p>Cada proyecto impulsa varias características de una empresa exitosa. En computadora, pasa el cursor sobre un proyecto para resaltar su aporte.</p></div>
  <div class="cov reveal">
    <div class="grid" id="grid"></div>
    <div class="gfoot" id="gfoot"></div>
    <div class="gridM" id="gridM"></div>
    <div class="legend"><span><i style="background:var(--leaf)"></i>Impacto alto</span><span><i style="background:#9CC5A9"></i>Impacto medio</span><span><i style="background:#F1EEE6"></i>Sin impacto directo</span></div>
  </div>
</div></section>

<section id="ruta" style="background:#EFEBE1"><div class="wrap">
  <div class="sec-h reveal"><span class="eyebrow">06 · Hoja de ruta</span>
    <h2>18 meses en tres horizontes</h2>
    <p>Primero lo urgente (El Niño), luego lo que escala el valor.</p></div>
  <div class="gantt reveal"><div class="gg" id="gg"></div>
    <div class="hz">
      <div><b>H1 · 0-6 meses</b>AgroClima-IA, plataforma de datos y piloto de trampas de FitoVision.</div>
      <div><b>H2 · 6-12 meses</b>MercadoIA y RiegoSmart en 2,000 ha piloto.</div>
      <div><b>H3 · 12-18 meses</b>FitoVision en packing y réplica en Uruguay y Colombia.</div>
    </div>
  </div>
</div></section>

<section id="retorno"><div class="wrap">
  <div class="sec-h reveal"><span class="eyebrow">07 · Retorno</span>
    <h2>¿Y si solo capturamos parte del beneficio?</h2>
    <p>Ajusta qué porcentaje del beneficio estimado se logra realmente. Así se ve cuánto margen de error tolera la inversión.</p></div>
  <div class="roi reveal">
    <div class="panel">
      <div class="sl"><label>Beneficio capturado <span id="pv">100 %</span></label>
        <input type="range" id="pct" min="20" max="120" step="5" value="100">
        <small>100 % = escenario del informe (rampa de US$ 1.5 M, 4.5 M y 5.5 M en 2027-2029).</small></div>
      <div class="big" id="roiv"></div>
      <p style="color:var(--mute);margin-top:6px">ROI estimado a 3 años = (beneficio − inversión − OPEX) / inversión</p>
      <p id="be" style="margin-top:14px;font-weight:600"></p>
    </div>
    <div class="panel">
      <b style="font-size:14px">Flujo neto acumulado (US$ M)</b>
      <div class="chart" id="chart"></div>
      <p class="note">Cifras estimadas, sujetas a validación en los pilotos.</p>
    </div>
  </div>
</div></section>

<section style="background:#EFEBE1;padding:64px 0"><div class="wrap">
  <div class="sec-h reveal" style="margin-bottom:24px"><span class="eyebrow">Equipo 2</span><h2>Quiénes proponen</h2></div>
  <div class="team" id="team"></div>
</div></section>

<footer><div class="wrap">
  <h4>Referencias</h4>
  <ol id="refs"></ol>
  <p class="disc">Propuesta académica, no afiliada a Camposol. Costos, beneficios, líneas base y metas son estimaciones del equipo. UNMSM · FISI · Inteligencia Artificial · Diciembre 2026.</p>
</div></footer>

<script>
const D = __DATA__;
const $ = s => document.querySelector(s);
const M = x => x >= 1e6 ? "US$ " + (x/1e6).toFixed(1) + " M" : "US$ " + Math.round(x/1e3) + " mil";
const CN = Object.fromEntries(D.caract);
const COLORS = {P1:"#E2552D", P2:"#2B7FB8", P3:"#2F7D4F", P4:"#C99A2E"};

/* hero kpis */
const roi3 = f => (f*D.rampa.reduce((a,b)=>a+b,0) - D.inv - 3*D.opex) / D.inv;
$("#k-inv").textContent = M(D.inv); $("#k-ben").textContent = M(D.ben); $("#k-roi").textContent = Math.round(roi3(1)*100) + " %";

/* nav */
addEventListener("scroll", () => $("#nav").classList.toggle("scrolled", scrollY > 10));

/* method */
const STEPS = [
  ["Análisis del sector", "Agroexportación peruana en récord (~US$ 15,300 M en 2026), pero con El Niño como mayor riesgo: alerta ENFEN, 63 % de probabilidad de evento muy fuerte y menor oferta de arándano."],
  ["Identificación de la empresa", "Camposol: integrada verticalmente, líder en arándano. Se tomaron su propósito y visión publicados y se propusieron una misión y cinco objetivos estratégicos (OE1-OE5)."],
  ["Levantamiento de necesidades", "Análisis de la cadena de valor (campo, packing, comercial, logística, corporativo): <b>8 necesidades</b> (N1-N8), con brecha actual, situación deseada y oportunidad de IA."],
  ["Mapeo con características de éxito", "Matriz necesidades × 11 características de una empresa exitosa. Las más críticas ante El Niño: resiliencia, rentabilidad, sostenibilidad y excelencia operativa."],
  ["Selección de tecnologías IA", "Series de tiempo (TFT), gradient boosting (LightGBM/XGBoost), visión por computadora (YOLOv8), teledetección (Sentinel-2), optimización (OR-Tools) e IA generativa (LLM + RAG)."],
  ["Priorización", "Siete candidatos evaluados con impacto (40 %), costo (20 %), tiempo (20 %) y complejidad (20 %). Se seleccionan los cuatro con puntaje ≥ 3.6. <a href='#simulador'>Pruébalo en el simulador →</a>"],
  ["Formulación de la cartera", "Cuatro proyectos con fichas, KPIs con línea base y meta, presupuesto, hoja de ruta en tres horizontes y gobierno ético de la IA."],
];
$("#steps").innerHTML = STEPS.map((s,i)=>`<div class="step${i?"":" on"}" data-i="${i}"><div class="n">${i+1}</div><h4>${s[0]}</h4></div>`).join("");
const showStep = i => { document.querySelectorAll(".step").forEach(e=>e.classList.toggle("on", +e.dataset.i===i));
  $("#stepDetail").innerHTML = `<b>Paso ${i+1}. ${STEPS[i][0]}.</b> ${STEPS[i][1]}`; };
document.querySelectorAll(".step").forEach(e => e.onclick = () => showStep(+e.dataset.i)); showStep(0);

/* projects */
const ICON = {P1:"🌡️", P2:"💧", P3:"🔬", P4:"📈"};
$("#ptabs").innerHTML = D.proyectos.map((p,i)=>`<button class="ptab${i?"":" on"}" style="--c:${COLORS[p.id]}" data-i="${i}">
  <div class="id">${ICON[p.id]} ${p.id} · ${p.horizonte}</div><div class="nm">${p.nombre}</div><div class="sb">${p.sub}</div></button>`).join("");
const showP = i => {
  const p = D.proyectos[i], cov = D.cobertura[p.id];
  document.querySelectorAll(".ptab").forEach(e=>e.classList.toggle("on", +e.dataset.i===i));
  const roi = Math.round((p.beneficio - p.opex)/p.inversion*100);
  $("#pdetail").innerHTML = `<div class="pdetail" style="--c:${COLORS[p.id]}">
    <div>
      <span class="eyebrow" style="color:${COLORS[p.id]}">${p.id} · Horizonte ${p.horizonte}</span>
      <h3>${p.nombre}</h3><span class="tech">${p.tecnologia}</span>
      <div class="blk"><b>Objetivo</b><p>${p.objetivo}</p></div>
      <div class="blk"><b>Problema</b><p>${p.problema}</p></div>
      <div class="blk"><b>Solución IA</b><p>${p.solucion}</p></div>
      <div class="blk"><b>Alineamiento</b><p>${p.alineamiento}</p></div>
    </div>
    <div>
      <div class="money"><div><div class="v">${M(p.inversion)}</div><div class="l">inversión</div></div>
        <div><div class="v">${M(p.beneficio)}</div><div class="l">beneficio / año</div></div>
        <div><div class="v">${roi} %</div><div class="l">ROI anual</div></div></div>
      <b style="font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mute)">Características de éxito</b>
      <div class="tags">${p.caracts.map(c=>`<span class="tag${cov[c]===2?" hi":""}">${c} ${CN[c]}</span>`).join("")}</div>
      <table><tr><th>KPI</th><th>Base</th><th>Meta</th></tr>
        ${p.kpis.map(k=>`<tr><td>${k[1]}<br><small style="color:var(--mute)">${k[0]} · ${k[4]}</small></td><td>${k[2]}</td><td class="meta">${k[3]}</td></tr>`).join("")}</table>
      <p class="note">Supuesto: ${p.supuesto}</p>
    </div></div>`;
};
document.querySelectorAll(".ptab").forEach(e => e.onclick = () => showP(+e.dataset.i)); showP(0);

/* simulator */
const CRIT = [["I","Impacto","Aporte a objetivos y mitigación de El Niño"],["C","Costo","5 = inversión baja"],["T","Tiempo","5 = genera valor rápido"],["X","Complejidad","5 = baja dificultad técnica y de datos"]];
let W = {I:40,C:20,T:20,X:20};
const BASE = new Set(D.candidatos.slice().sort((a,b)=>score(b,{I:40,C:20,T:20,X:20})-score(a,{I:40,C:20,T:20,X:20})).slice(0,4).map(c=>c.id));
function score(c,w){const s=w.I+w.C+w.T+w.X||1;return (c.I*w.I+c.C*w.C+c.T*w.T+c.X*w.X)/s;}
function rank(w){return D.candidatos.slice().sort((a,b)=>score(b,w)-score(a,w)||b.I-a.I);}
$("#sliders").innerHTML = CRIT.map(([k,n,h])=>`<div class="sl"><label>${n}<span id="v${k}"></span></label>
  <input type="range" min="0" max="60" step="5" value="${W[k]}" data-k="${k}"><small>${h}</small></div>`).join("");
$("#bars").innerHTML = D.candidatos.map(c=>`<div class="bar" id="b-${c.id}"><div class="nm">${c.nombre}<small>${c.desc}</small></div>
  <div class="track"><div class="fill"></div></div><div class="sc"></div></div>`).join("");
const ROWH = 52;
document.querySelector("#bars").style.position="relative";
document.querySelector("#bars").style.height = (D.candidatos.length*ROWH) + "px";
function renderSim(){
  const s = W.I+W.C+W.T+W.X||1;
  CRIT.forEach(([k])=>$("#v"+k).textContent = Math.round(W[k]/s*100)+" %");
  const r = rank(W), top = new Set(r.slice(0,4).map(c=>c.id));
  r.forEach((c,i)=>{const el=$("#b-"+c.id), v=score(c,W);
    el.style.position="absolute"; el.style.left=0; el.style.right=0; el.style.transform=`translateY(${i*ROWH}px)`;
    el.classList.toggle("sel", top.has(c.id));
    el.querySelector(".fill").style.width=(v/5*100)+"%"; el.querySelector(".sc").textContent=v.toFixed(2);});
  const out=[...BASE].filter(x=>!top.has(x)), inn=[...top].filter(x=>!BASE.has(x));
  const nm = id => D.candidatos.find(c=>c.id===id).nombre;
  const v=$("#verdict");
  if(!out.length){v.className="verdict ok"; v.innerHTML="✓ Con estos pesos la cartera es la misma: <b>"+[...top].map(nm).join(", ")+"</b>.";}
  else{v.className="verdict chg"; v.innerHTML="Cambia la cartera: entra <b>"+inn.map(nm).join(", ")+"</b> y sale <b>"+out.map(nm).join(", ")+"</b>.";}
}
document.querySelectorAll("#sliders input").forEach(e=>e.oninput=()=>{W[e.dataset.k]=+e.value;renderSim();});
document.querySelectorAll(".presets button").forEach(b=>b.onclick=()=>{const p=b.dataset.p.split(",").map(Number);
  ["I","C","T","X"].forEach((k,i)=>{W[k]=p[i];document.querySelector(`#sliders input[data-k=${k}]`).value=p[i];});renderSim();});
renderSim();
/* robustness: random weights where impact is the largest weight */
(function(){let n=0,ok=0;for(let i=0;i<5000;i++){const w={I:Math.random(),C:Math.random(),T:Math.random(),X:Math.random()};
  if(w.I<Math.max(w.C,w.T,w.X))continue;n++;const t=new Set(rank(w).slice(0,4).map(c=>c.id));if([...BASE].every(x=>t.has(x)))ok++;}
  $("#robust").innerHTML=`Análisis de sensibilidad: en <b>${(ok/n*100).toFixed(0)} %</b> de ${n.toLocaleString("es-PE")} combinaciones aleatorias de pesos en las que el impacto es el criterio de mayor peso, la cartera seleccionada no cambia.`;})();

/* coverage */
const codes = D.caract.map(c=>c[0]); const rows = Object.keys(D.cobertura);
let g = `<div></div>` + codes.map(c=>`<div class="gh" data-c="${c}">${c}<br>${CN[c]}</div>`).join("");
rows.forEach(r=>{const lab = r.startsWith("P") ? r+" "+D.proyectos.find(p=>p.id===r).nombre : r;
  g += `<div class="gr" data-r="${r}">${lab}</div>` + codes.map(c=>{const v=D.cobertura[r][c]||0;
    return `<div class="cell l${v}" data-r="${r}" data-c="${c}" title="${lab} → ${CN[c]}: ${v===2?"impacto alto":v===1?"impacto medio":"sin impacto directo"}"></div>`;}).join("");});
$("#grid").innerHTML = g;
$("#gfoot").innerHTML = `<div style="text-align:left;color:var(--mute);font-weight:600">Cubierta</div>` + codes.map(c=>rows.some(r=>D.cobertura[r][c])?"<div>✓</div>":"<div style='color:var(--heat)'>✗</div>").join("");
const short = r => r.startsWith("P") ? r : "Hub";
$("#gridM").innerHTML = `<div></div>` + rows.map(r=>`<div class="gh">${short(r)}</div>`).join("") +
  codes.map(c=>`<div class="gr">${c} ${CN[c]}</div>` + rows.map(r=>{const v=D.cobertura[r][c]||0;return `<div class="cell l${v}"></div>`;}).join("")).join("");
const grid=$("#grid");
grid.querySelectorAll(".gr").forEach(e=>{e.onmouseenter=()=>{grid.classList.add("focus");grid.querySelectorAll(`.cell[data-r="${e.dataset.r}"]`).forEach(c=>c.classList.add("f"));};
  e.onmouseleave=()=>{grid.classList.remove("focus");grid.querySelectorAll(".cell.f").forEach(c=>c.classList.remove("f"));};});
grid.querySelectorAll(".gh").forEach(e=>{e.onmouseenter=()=>{grid.classList.add("focus");grid.querySelectorAll(`.cell[data-c="${e.dataset.c}"]`).forEach(c=>c.classList.add("f"));};
  e.onmouseleave=()=>{grid.classList.remove("focus");grid.querySelectorAll(".cell.f").forEach(c=>c.classList.remove("f"));};});

/* gantt */
const GC = t => t.startsWith("P1")?COLORS.P1:t.startsWith("P2")?COLORS.P2:t.startsWith("P3")?COLORS.P3:t.startsWith("P4")?COLORS.P4:t.startsWith("Agro")?"#123B2A":"#8A9A90";
$("#gg").innerHTML = `<div></div>` + D.trimestres.map(q=>`<div class="q">${q}</div>`).join("") +
  D.gantt.map(([t,b])=>`<div class="t">${t}</div>` + b.map(x=>`<div class="b${x?" on":""}" style="--c:${GC(t)}"></div>`).join("")).join("");

/* roi */
function renderRoi(){
  const f=$("#pct").value/100; $("#pv").textContent=Math.round(f*100)+" %";
  const r=roi3(f); $("#roiv").textContent=Math.round(r*100)+" %"; $("#roiv").style.color=r<0?"var(--heat)":"var(--leaf)";
  let acc=-D.inv; const pts=[["Inversión",acc]];
  D.rampa.forEach((b,i)=>{acc+=f*b-D.opex; pts.push([String(2027+i),acc]);});
  const mx=Math.max(...pts.map(p=>Math.abs(p[1])));
  $("#chart").innerHTML=pts.map(([l,v])=>`<div class="col"><strong>${(v/1e6).toFixed(1)}</strong><div class="bb${v<0?" neg":""}" style="height:${Math.abs(v)/mx*150}px"></div><span>${l}</span></div>`).join("");
  const be=(D.inv+3*D.opex)/D.rampa.reduce((a,b)=>a+b,0);
  $("#be").innerHTML = f>=be ? `La inversión se recupera en 3 años incluso capturando solo el <b>${Math.ceil(be*100)} %</b> del beneficio estimado.` : `<span style="color:var(--heat)">Por debajo del ${Math.ceil(be*100)} % del beneficio, la inversión no se recupera en 3 años.</span>`;
}
$("#pct").oninput=renderRoi; renderRoi();

/* team & refs */
$("#team").innerHTML = D.integrantes.map(([ap,nom,cod,rol])=>{const ini=(nom[0]+ap[0]).toUpperCase();
  return `<div class="mem"><div class="av">${ini}</div><div><b>${nom.split(" ")[0]} ${ap}</b><small>${rol==="Líder"?"Líder del equipo":"Integrante"}</small><small style="display:block">Código ${cod}</small></div></div>`;}).join("");
$("#refs").innerHTML = D.refs.map(r=>{const m=r.match(/(https?:\/\/\S+)$/); return `<li>${m?r.replace(m[1],`<a href="${m[1]}" target="_blank" rel="noopener">${m[1].replace(/^https?:\/\//,"").slice(0,48)}…</a>`):r}</li>`;}).join("");

/* reveal on scroll */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);}}),{threshold:.12});
document.querySelectorAll(".reveal").forEach(e=>io.observe(e));
</script>
</body>
</html>
"""

page = TEMPLATE.replace("__DATA__", json.dumps(DATA, ensure_ascii=False))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(page)
print("OK", os.path.abspath(OUT))
