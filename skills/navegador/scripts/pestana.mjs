#!/usr/bin/env node
// Usa el Chromium de Franco (CDP en 9222) en el perfil correcto y sin robarle el foco: cada tarea trabaja en su propia
// ventana, que Hyprland manda al espacio 9 (regla chromium-agent-workspace-9: ventanas que nacen en about:blank).
// Uso:
//   node pestana.mjs perfiles              los perfiles que existen
//   node pestana.mjs abrir <perfil> <url>  abre una ventana en el espacio 9 e imprime el id (abre el perfil si está cerrado)
//   node pestana.mjs buscar <texto>        pestañas ya abiertas, en todos los perfiles, cuya dirección o título lo contenga
//   node pestana.mjs js <id> <código>      corre JavaScript en esa pestaña (acepta await) e imprime el resultado
//   node pestana.mjs clic <id> <selector>  clic de mouse real en el primer elemento visible (selector CSS o texto=Guardar)
//   node pestana.mjs escribir <id> <selector> <texto>  reemplaza lo que haya en ese campo
//   node pestana.mjs captura <id> <png>    guarda una captura de esa pestaña
//   node pestana.mjs cerrar <id>           cierra esa pestaña, solo si la abrió este script
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn } from 'node:child_process';

const PUERTO = process.env.CDP_PUERTO || 9222;
const salir = (t) => { console.error(t); process.exit(1); };
const [accion, a, b, c] = process.argv.slice(2);
const argumentos = { perfiles: 0, buscar: 1, abrir: 2, js: 2, clic: 2, escribir: 3, captura: 2, cerrar: 1 }[accion];
if (argumentos === undefined || [a, b, c].filter((x) => x !== undefined).length < argumentos)
  salir('Uso: pestana.mjs perfiles | buscar <texto> | abrir <perfil> <url> | js <id> <código> | clic <id> <selector> | escribir <id> <selector> <texto> | captura <id> <png> | cerrar <id>');

// Sitios que cierran la sesión anterior si se abren dos veces: se usa siempre la pestaña que ya está.
const UNA_SOLA = ['web.whatsapp.com'];
const REGISTRO = path.join(os.homedir(), '.cache/pestana-agentes');
const mias = () => (fs.existsSync(REGISTRO) ? fs.readFileSync(REGISTRO, 'utf8').split('\n').filter(Boolean) : []);

const version = await fetch(`http://127.0.0.1:${PUERTO}/json/version`).then((r) => r.json()).catch(() => null);
if (!version) salir(`El Chromium de Franco no responde en el puerto ${PUERTO}. Avisale: se abre con chromium-cdp.`);
const ws = new WebSocket(version.webSocketDebuggerUrl);
await new Promise((ok, mal) => { ws.onopen = ok; ws.onerror = () => mal(new Error('sin conexión CDP')); });
let n = 0;
const espera = new Map();
ws.onmessage = (e) => {
  const m = JSON.parse(e.data);
  const p = espera.get(m.id);
  if (!p) return;
  espera.delete(m.id);
  m.error ? p.mal(new Error(m.error.message)) : p.ok(m.result);
};
const cdp = (method, params = {}, sessionId) =>
  new Promise((ok, mal) => { espera.set(++n, { ok, mal }); ws.send(JSON.stringify({ id: n, method, params, sessionId })); });

const nombres = () => {
  const f = path.join(os.homedir(), '.config/chromium/Local State');
  const info = JSON.parse(fs.readFileSync(f, 'utf8')).profile.info_cache;
  return Object.fromEntries(Object.entries(info).map(([carpeta, v]) => [carpeta, v.name]));
};
const paginas = async () => (await cdp('Target.getTargets')).targetInfos.filter((t) => t.type === 'page');
const coincide = (p, pedido) => [p.nombre, p.nombre.split('@')[0], p.carpeta].some((s) => s.toLowerCase() === pedido.toLowerCase());
const esperar = (ms) => new Promise((r) => setTimeout(r, ms));

async function evaluar(expression, sessionId) {
  const r = await cdp('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true, replMode: true }, sessionId);
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
  return r.result.value;
}

// Corre en la página: busca el elemento, lo trae a la vista y comprueba que nada lo tape.
const ubicar = (sel) => {
  const visible = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden'; };
  const texto = sel.startsWith('texto=') && sel.slice(6).trim().toLowerCase();
  const lista = texto
    ? [...document.querySelectorAll('a,button,input,label,summary,[role],[onclick]')].filter((e) => (e.innerText || e.value || e.getAttribute('aria-label') || '').trim().toLowerCase() === texto)
    : [...document.querySelectorAll(sel)];
  const e = lista.find(visible);
  if (!e) return { error: `No hay ningún elemento visible para "${sel}".` };
  e.scrollIntoView({ block: 'center', behavior: 'instant' });
  const r = e.getBoundingClientRect(), x = r.x + r.width / 2, y = r.y + r.height / 2;
  const arriba = document.elementFromPoint(x, y);
  if (!arriba || !(e.contains(arriba) || arriba.contains(e))) return { error: `Algo tapa "${sel}": ${arriba ? arriba.outerHTML.slice(0, 120) : 'fuera de la vista'}` };
  return { x, y, que: e.outerHTML.slice(0, 100) };
};

async function ventana(carpeta) {
  const antes = new Set((await paginas()).map((t) => t.targetId));
  spawn('/usr/bin/chromium', [`--user-data-dir=${os.homedir()}/.config/chromium-cdp`, `--profile-directory=${carpeta}`, '--new-window', 'about:blank'], { detached: true, stdio: 'ignore' }).unref();
  for (let i = 0; i < 50; i++) {
    await esperar(200);
    const nueva = (await paginas()).find((t) => !antes.has(t.targetId) && t.url === 'about:blank');
    if (nueva) {
      await esperar(300); // tiene que nacer en blanco para que Hyprland la mande al espacio 9
      return nueva.targetId;
    }
  }
}

async function abrir(pedido, url) {
  const unica = UNA_SOLA.find((h) => new URL(url).hostname === h);
  const ya = unica && (await paginas()).find((t) => t.url.startsWith(`https://${unica}`));
  if (ya) return console.log(`ya estaba abierta: usá esta, no abras otra ni la cierres\nid: ${ya.targetId}`);

  const todos = Object.entries(nombres()).map(([carpeta, nombre]) => ({ carpeta, nombre }));
  const perfil = todos.find((p) => coincide(p, pedido));
  if (!perfil) throw new Error(`No existe el perfil "${pedido}". Hay: ${todos.map((p) => p.nombre).join(', ')}.`);
  // Por CDP solo se puede abrir en el último perfil usado; con --profile-directory se elige siempre el correcto.
  // El candado evita que dos agentes que abren a la vez se confundan de ventana.
  const candado = `${REGISTRO}.abriendo`;
  fs.mkdirSync(path.dirname(REGISTRO), { recursive: true });
  for (let i = 0; ; i++) {
    try { fs.mkdirSync(candado); break; } catch {
      if (i >= 75) fs.rmSync(candado, { recursive: true, force: true });
      else await esperar(200);
    }
  }
  let id;
  try {
    id = await ventana(perfil.carpeta);
    // Los enlaces que Franco toca en otras apps se abren en el último perfil usado: que siga siendo Work.
    if (id && perfil.carpeta !== 'Default') {
      const work = await ventana('Default');
      if (work) await cdp('Target.closeTarget', { targetId: work });
    }
  } finally {
    fs.rmSync(candado, { recursive: true, force: true });
  }
  if (!id) throw new Error(`No pude abrir el perfil ${perfil.nombre}. Avisale a Franco.`);
  fs.appendFileSync(REGISTRO, `${id}\n`);
  const { sessionId } = await cdp('Target.attachToTarget', { targetId: id, flatten: true });
  await cdp('Page.navigate', { url: 'chrome://version' }, sessionId);
  let ruta = '';
  for (let i = 0; i < 25 && !ruta; i++) {
    await esperar(200);
    ruta = await evaluar("document.querySelector('#profile_path')?.textContent || ''", sessionId);
  }
  if (path.basename(ruta.trim()) !== perfil.carpeta) {
    await cdp('Target.closeTarget', { targetId: id });
    throw new Error(`Se abrió "${ruta}" en vez de ${perfil.nombre}. No sigas: avisale a Franco.`);
  }
  await cdp('Page.navigate', { url }, sessionId);
  console.log(`perfil: ${perfil.nombre}\nid: ${id}`);
}

try {
  if (accion === 'cerrar') {
    if (!mias().includes(a)) throw new Error('Esa pestaña no la abrió este script: es de Franco, no se cierra.');
    await cdp('Target.closeTarget', { targetId: a });
    fs.writeFileSync(REGISTRO, mias().filter((x) => x !== a).map((x) => `${x}\n`).join(''));
    console.log(`cerrada: ${a}`);
  } else if (accion === 'buscar') {
    const hay = (await paginas()).filter((t) => `${t.url} ${t.title}`.toLowerCase().includes(a.toLowerCase()));
    for (const t of hay) console.log(`${t.targetId}${mias().includes(t.targetId) ? ' (de un agente)' : ''}  ${t.title.slice(0, 60)}  ${t.url.slice(0, 90)}`);
    if (!hay.length) console.log('ninguna');
  } else if (['js', 'clic', 'escribir', 'captura'].includes(accion)) {
    const { sessionId } = await cdp('Target.attachToTarget', { targetId: a, flatten: true });
    // La página se comporta como si estuviera al frente, sin estarlo.
    await cdp('Emulation.setFocusEmulationEnabled', { enabled: true }, sessionId);
    // Solo en ventanas propias: si es angosta, los sitios muestran la versión de celular.
    if (mias().includes(a) && (await evaluar('innerWidth', sessionId)) < 1100)
      await cdp('Emulation.setDeviceMetricsOverride', { width: 1440, height: 900, deviceScaleFactor: 1, mobile: false }, sessionId);
    if (accion === 'captura') {
      const { data } = await cdp('Page.captureScreenshot', { format: 'png' }, sessionId);
      fs.writeFileSync(b, Buffer.from(data, 'base64'));
      console.log(`captura: ${path.resolve(b)}`);
    } else if (accion === 'clic' || accion === 'escribir') {
      const punto = await evaluar(`(${ubicar})(${JSON.stringify(b)})`, sessionId);
      if (punto.error) throw new Error(punto.error);
      const mouse = (type) => cdp('Input.dispatchMouseEvent', { type, x: punto.x, y: punto.y, button: 'left', clickCount: 1 }, sessionId);
      await mouse('mousePressed');
      await mouse('mouseReleased');
      if (accion === 'escribir') {
        await evaluar("(() => { const e = document.activeElement; e.select ? e.select() : document.execCommand('selectAll'); })()", sessionId);
        await cdp('Input.insertText', { text: c }, sessionId);
      }
      console.log(`${accion}: ${punto.que}`);
    } else {
      const v = await evaluar(b, sessionId);
      console.log(typeof v === 'string' ? v : JSON.stringify(v, null, 1) ?? '');
    }
  } else {
    if (accion === 'perfiles') console.log(Object.entries(nombres()).map(([carpeta, nombre]) => `${nombre}  (${carpeta})`).join('\n'));
    else await abrir(a, b);
  }
} catch (e) {
  console.error(e.message);
  process.exitCode = 1;
} finally {
  ws.close();
}
