// A kit as the game's own strip drawer lays it, over a real sky; needs no dev server:
//   node pk_kit_preview.mjs --out <folder> [--kits pk-road,pk-wall] [--sky pk-sky-road]
//     [--shade 26343c] [--depth 0.3] [--back 6a7a78]
// writes <kit>-x1.png (three screens wide) and <kit>-x3-<n>.png, a screen each at three times.
// After Sambor Prei Kuk's kit_sheet.mjs.
import { spawn } from 'node:child_process';
import { mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { createServer } from 'node:http';
import { homedir, tmpdir } from 'node:os';
import { extname, join, normalize } from 'node:path';
import { setTimeout as sleep } from 'node:timers/promises';
import { parseArgs } from 'node:util';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const text = (value) => ({ type: 'string', default: value });
const { values } = parseArgs({
  options: {
    ...{ out: text(`${tmpdir()}/pk-kits`), kits: text('pk-road'), sky: text('pk-sky-road') },
    ...{ shade: text('26343c'), depth: text('0.3'), back: text('56666a') },
  },
});

const REPO = new URL('../../../../', import.meta.url).pathname;
const SKIES = join(homedir(), 'ComfyUI-Shared/output/preah-khan-pixel/native/');
const PAGE = '/concepts/stages/preah-khan-kampong-svay/scripts/pk_kit_preview_page.js';
const TYPES = { '.js': 'text/javascript', '.png': 'image/png' };
const fileOf = (path) =>
  path.startsWith('/sky/') ? join(SKIES, path.slice('/sky/'.length)) : join(REPO, path);
const server = createServer(async (request, response) => {
  const path = normalize(new URL(request.url, 'http://localhost').pathname);
  const body = await readFile(fileOf(path)).catch(() => null);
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

const profile = await mkdtemp(`${tmpdir()}/pk-kits-`);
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
  for (const name of values.kits.split(',')) {
    const spec = { ...values, name, depth: Number(values.depth) };
    const pictures = await run(`kitPreview(${JSON.stringify(spec)})`);
    for (const [part, picture] of Object.entries(pictures)) {
      await writeFile(`${values.out}/${name}-${part}.png`, picture, 'base64');
      console.log(`${values.out}/${name}-${part}.png`);
    }
  }
} finally {
  await new Promise((resolve) => chrome.once('exit', resolve).kill());
  await rm(profile, { recursive: true, force: true, maxRetries: 9 });
  server.close();
}
