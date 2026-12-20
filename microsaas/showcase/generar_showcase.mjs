// Regenera index.html desde el arte de Nexi de la landing: node generar_showcase.mjs (requiere el repo Lan-nexo-data al lado).
import { nexiPortraitSvg, nexiBadgeSvg } from 'file:///C:/Users/Salazar/Documents/Proyectos%202026/Lan-nexo-data/components/design_system/nexiArt.mjs';
import fs from 'node:fs';
const HOST = 'http://100.101.185.36';
const P = [
  ['Nexo Concilia','Finanzas','Conciliación bancaria automática','Banco vs. libro mayor: referencia, monto y fecha. Diferencias y partidas en tránsito en segundos.','demo4 + starter API','ok',8504],
  ['Nexo Cobra','Finanzas','Cartera y cobranza en piloto automático','Antigüedad de saldos, estados de cuenta masivos y recordatorios por días de mora.','demo12 + demo7','ok',8502],
  ['Nexo SRI','Tributario','ATS y anexos sin dolor','Validación de RUC, XML del ATS y cruce de facturas vs. retenciones.','demo6 + demo1','wip',null],
  ['Nexo Alertas','Finanzas','Nada vuelve a vencerse','Contratos, pólizas, garantías y permisos con semáforo y alertas por correo.','demo8','ok',8508],
  ['Nexo Cotiza','Comercial','Cotizaciones con IA en minutos','PDF profesional con su marca y resumen comercial redactado por IA.','demo10','ok',8505],
  ['Nexo Precios','Comercial','Vigile a su competencia','Extracción y comparación de precios con alertas por diferencias.','demo13','ok',8503],
  ['Nexo Asistente','Datos e IA','La IA que conoce su empresa','Chat sobre manuales y políticas internas, citando la fuente.','demo15','ok',8506],
  ['Nexo Insights','Datos e IA','Inteligencia financiera sectorial','ETL de estados financieros de Supercias: compárese con su sector.','Demo11','ok',null],
  ['Nexo Talento','Talento','RRHH y nómina a la ecuatoriana','Asistencia con geolocalización y evaluación de desempeño 360°.','demo9 + demo14','wip',3000],
];
const card = ([n,a,t,d,src,st,port]) => `
  <article class="card">
    <div class="top"><span class="area">${a}</span><span class="st ${st}">${st==='ok'?'Demo funcional':'En desarrollo'}</span></div>
    <h3>${n}</h3><p class="tag">${t}</p><p>${d}</p>
    <div class="foot"><code>${src}</code>${port?`<a href="${HOST}:${port}" target="_blank" rel="noopener">Abrir demo →</a>`:'<span class="muted">Demo local</span>'}</div>
  </article>`;
const html = `<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Nexo Data · Productos Micro-SaaS</title>
<link rel="icon" href="../brand/nexi-logo.svg">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
body{background:#050505;color:#e4e4e7;font-family:Inter,system-ui,sans-serif;line-height:1.6}
body:before{content:"";position:fixed;inset:0;background:radial-gradient(ellipse at 70% 10%,rgba(168,85,247,.22),transparent 55%),radial-gradient(ellipse at 10% 90%,rgba(232,121,249,.1),transparent 50%);pointer-events:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px;position:relative}
header{display:flex;align-items:center;gap:12px;padding:22px 0}
header b{font-family:'Space Grotesk',system-ui,sans-serif;font-size:22px;color:#fff}header b span{color:#c084fc}
.hero{display:grid;grid-template-columns:1.2fr .8fr;gap:30px;align-items:center;padding:30px 0 50px}
.kick{font-family:monospace;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#c084fc;margin-bottom:14px}
h1{font-family:'Space Grotesk',system-ui,sans-serif;font-size:clamp(2.2rem,5vw,3.8rem);line-height:1.05;color:#fff;letter-spacing:-.03em;margin-bottom:18px}
h1 em{font-style:normal;background:linear-gradient(135deg,#c084fc,#e879f9);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{color:#a1a1aa;font-size:18px;font-weight:300;max-width:560px}
.nexi{display:flex;justify-content:center;filter:drop-shadow(0 20px 50px rgba(147,51,234,.5));animation:f 6s ease-in-out infinite}
@keyframes f{50%{transform:translateY(-10px)}}
.modes{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:40px}
.mode{border-radius:22px;padding:24px;border:1px solid rgba(255,255,255,.1);background:#0a0a0a}
.mode.p{background:linear-gradient(135deg,rgba(147,51,234,.3),rgba(192,38,211,.12));border-color:rgba(192,132,252,.45)}
.mode h2{font-family:'Space Grotesk',system-ui,sans-serif;color:#fff;font-size:20px;margin-bottom:8px}.mode li{margin-left:18px;color:#d4d4d8;font-size:14.5px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;padding-bottom:60px}
.card{background:linear-gradient(180deg,rgba(168,85,247,.08),#0a0a0a 40%);border:1px solid rgba(255,255,255,.08);border-radius:22px;padding:22px;display:flex;flex-direction:column;transition:.3s}
.card:hover{transform:translateY(-5px);border-color:rgba(192,132,252,.5);box-shadow:0 0 40px rgba(168,85,247,.18)}
.top{display:flex;justify-content:space-between;margin-bottom:12px}
.area{font-family:monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#c084fc}
.st{font-size:11px;font-weight:600;padding:3px 9px;border-radius:99px}.st.ok{color:#22c55e;background:#22c55e18}.st.wip{color:#f59e0b;background:#f59e0b18}
.card h3{font-family:'Space Grotesk',system-ui,sans-serif;color:#fff;font-size:21px}.tag{color:#e9d5ff;font-size:14px;margin-bottom:8px}
.card p{font-size:14px;color:#a1a1aa;font-weight:300}
.foot{margin-top:auto;padding-top:14px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid rgba(255,255,255,.06);margin-top:16px}
code{font-size:12px;color:#71717a}.foot a{color:#e9d5ff;text-decoration:none;font-weight:600;font-size:13px}.muted{color:#71717a;font-size:12px}
footer{border-top:1px solid rgba(255,255,255,.06);padding:24px 0;color:#71717a;font-size:13px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
@media(max-width:900px){.hero,.modes{grid-template-columns:1fr}.grid{grid-template-columns:1fr 1fr}.nexi{order:-1}.nexi svg{width:240px;height:auto}}
@media(max-width:600px){.grid{grid-template-columns:1fr}}
</style></head><body><div class="wrap">
<header>${nexiBadgeSvg({ uid: 'h', size: 40 })}<b>nexo<span>data</span></b></header>
<section class="hero"><div>
<div class="kick">/// Productos Micro-SaaS · Hecho en Guayaquil</div>
<h1>Software listo para usar. <em>Por suscripción, sin instalar nada.</em></h1>
<p class="lead">Automatizaciones que más piden las empresas ecuatorianas, convertidas en productos pequeños, enfocados y seguros. Cada uno nace de un demo que ya funciona.</p>
</div><div class="nexi">${nexiPortraitSvg({ uid: 's', width: 320 })}</div></section>
<section class="modes">
<div class="mode p"><h2>Opción 1 · Micro-SaaS Nexo</h2><ul><li>Suscripción mensual por empresa</li><li>Activación rápida, sin servidores propios</li><li>Mejoras y soporte incluidos</li></ul></div>
<div class="mode"><h2>Opción 2 · Proyecto a medida</h2><ul><li>Integración con su CRM, ERP y bancos</li><li>Mini ERP o herramienta interna</li><li>El código y los datos son suyos</li></ul></div>
</section>
<section class="grid">${P.map(card).join('')}</section>
<footer><span>Nexo Data · IA · Datos · Seguridad</span><span>Demos en red privada Tailscale · contacto@nexodata.ec</span></footer>
</div></body></html>`;
fs.writeFileSync('C:/Users/Salazar/Documents/Proyectos 2026/Demos/microsaas/showcase/index.html', html);
console.log('showcase ok');
