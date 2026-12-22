// the six kits as the game's own drawer lays them, no dev server needed:
//   node kit_sheet.mjs --out <folder> [--kits sp-moat,sp-forest]
// writes <kit>.png, the game's canvas size (two pixels to a world pixel), three screens wide
import { spawn } from 'node:child_process';
import { mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import { tmpdir } from 'node:os';
import { extname, join, normalize } from 'node:path';
import { setTimeout as sleep } from 'node:timers/promises';
import { parseArgs } from 'node:util';
import { SCENES } from './kit_sheet_scenes.mjs';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const text = (value) => ({ type: 'string', default: value });
const { values } = parseArgs({
  options: { out: text(`${tmpdir()}/sp-kits`), kits: text(Object.keys(SCENES).join()) },
});

// the whole repo, so the page loads the drawer and the pictures as the game does
const REPO = new URL('../../../../', import.meta.url).pathname;
const PAGE = '/concepts/stages/sambor-prei-kuk/scripts/kit_sheet_page.js';
const TYPES = { '.js': 'text/javascript', '.png': 'image/png' };
const server = createServer(async (request, response) => {
  const path = normalize(new URL(request.url, 'http://localhost').pathname);
  const body = await readFile(join(REPO, path)).catch(() => null);
  response.writeHead(body || path === '/' ? 200 : 404, {
    'content-type': TYPES[extname(path)] ?? 'text/html',
  });
  response.end(body ?? '');
});

async function until(look) {
  for (let i = 0; i < 400; i++) {
    const found = await look().catch(() => null);
    if (found) {
      return found;
    }

    await sleep(50);
  }

  throw new Error(`gave up waiting for ${look}`);
}

async function openTab(browserPort) {
  const made = await fetch(`http://127.0.0.1:${browserPort}/json/new`, { method: 'PUT' });
  const socket = new WebSocket((await made.json()).webSocketDebuggerUrl);
  const waiting = [];
  await new Promise((resolve) => socket.addEventListener('open', resolve, { once: true }));
  socket.addEventListener('message', ({ data }) => {
    const { id, result, error } = JSON.parse(data);
    waiting[id]?.(result ?? { exceptionDetails: error });
  });

  return async (method, params = {}) => {
    const answer = new Promise((resolve) => waiting.push(resolve));
    socket.send(JSON.stringify({ id: waiting.length - 1, method, params }));
    const { exceptionDetails, ...result } = await answer;
    if (exceptionDetails) {
      throw new Error(`${method}: ${JSON.stringify(exceptionDetails).slice(0, 900)}`);
    }

    return result.result?.value ?? result;
  };
}

const profile = await mkdtemp(`${tmpdir()}/sp-kits-`);
const flags = ['--headless=new', '--mute-audio', '--no-first-run', '--remote-debugging-port=0'];
await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const chrome = spawn(CHROME, [...flags, `--user-data-dir=${profile}`], { stdio: 'ignore' });
try {
  const portFile = `${profile}/DevToolsActivePort`;
  const [browserPort] = (await until(() => readFile(portFile, 'utf8'))).split('\n');
  const tab = await openTab(browserPort);
  const run = (expression) =>
    tab('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
  await tab('Page.enable');
  await tab('Page.navigate', { url: `http://127.0.0.1:${server.address().port}/` });
  await until(() => run('document.readyState === "complete" && location.port !== ""'));
  await run(`import('${PAGE}').then(() => true)`);
  await mkdir(values.out, { recursive: true });
  for (const kit of values.kits.split(',')) {
    const picture = await run(`kitSheet(${JSON.stringify(SCENES[kit])})`);
    await writeFile(`${values.out}/${kit}.png`, picture, 'base64');
    console.log(`${values.out}/${kit}.png`);
  }
} finally {
  await new Promise((resolve) => chrome.once('exit', resolve).kill());
  await rm(profile, { recursive: true, force: true, maxRetries: 9 });
  server.close();
}
