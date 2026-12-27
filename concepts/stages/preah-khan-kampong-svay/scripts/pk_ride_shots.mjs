// The elephant and the raft in the real game, on the tests' own road (test/support/baray-ride.js)
// laid with our kits; needs no dev server:
//   node pk_ride_shots.mjs --out <folder> [--zone 1] [--every 120] [--ticks 2400] [--from 0] [--coop]
//     [--beat 90] [--walk]
// The tour's autopilot plays; --beat has every raider beaten that many ticks after he comes aboard.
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
    ...{ out: text(`${tmpdir()}/pk-ride`), zone: text('1'), every: text('120') },
    ...{ ticks: text('2400'), from: text('0'), beat: text('120') },
    ...{ coop: { type: 'boolean' }, walk: { type: 'boolean' } },
  },
});

const REPO = new URL('../../../../', import.meta.url).pathname;
const GAME = '/apps/web/games/steel-and-dust-2/';
const SKY = join(homedir(), 'ComfyUI-Shared/output/preah-khan-pixel/native/pk-sky-baray.png');
const PAGE = '/concepts/stages/preah-khan-kampong-svay/scripts/pk_ride_shots_page.js';
const TYPES = { '.js': 'text/javascript', '.png': 'image/png' };
// the tests' road asks Vitest only to tidy up after it
const IMPORTS = { imports: { vitest: 'data:text/javascript,export const afterAll = () => {};' } };
const HTML = `<!doctype html><script type="importmap">${JSON.stringify(IMPORTS)}</script>`;

function fileOf(path) {
  if (path.endsWith('/look-sky.png')) {
    return SKY;
  }

  return join(REPO, path);
}

const server = createServer(async (request, response) => {
  const path = normalize(new URL(request.url, 'http://localhost').pathname);
  const water = path.replace('preah-khan/lake', 'tonle-sap/lake');
  const body =
    (await readFile(fileOf(path)).catch(() => null)) ??
    (await readFile(fileOf(water)).catch(() => null));
  response.writeHead(body || path === '/' ? 200 : 404, {
    'content-type': TYPES[extname(path)] ?? 'text/html',
  });
  response.end(body ?? HTML);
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

const profile = await mkdtemp(`${tmpdir()}/pk-ride-`);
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
  await run(`startRide(${JSON.stringify({ ...values, base: GAME })})`);
  const { from, every, ticks } = values;
  for (let tick = Number(from); tick <= Number(ticks); tick += Number(every)) {
    const { picture, said } = await run(`rideShot(${tick})`);
    const name = `${values.out}/z${values.zone}-${String(tick).padStart(5, '0')}.png`;
    await writeFile(name, picture, 'base64');
    console.log(name, said);
  }
} finally {
  await new Promise((resolve) => chrome.once('exit', resolve).kill());
  await rm(profile, { recursive: true, force: true, maxRetries: 9 });
  server.close();
}
