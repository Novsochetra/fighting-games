// The Garuda Court's fight in the real game, move by move, on the dev server's map tour:
//   node pk_court_shots.mjs --out <folder> [--only calm,swoop] [--hero moss] [--port 9065] [--at 100]
// Krut is told his move and pictures are kept at chosen ticks of it; the hero stands at `--at`, unhurt.
import { spawn } from 'node:child_process';
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { setTimeout as sleep } from 'node:timers/promises';
import { parseArgs } from 'node:util';
import { SETUP } from './pk_court_shots_page.js';
import { SCENES } from './pk_court_shots_scenes.js';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const text = (value) => ({ type: 'string', default: value });
const { values } = parseArgs({
  options: {
    ...{ out: text('court-shots'), only: text(''), hero: text('moss') },
    ...{ port: text('9065'), at: text('100') },
  },
});

const profile = mkdtempSync(join(tmpdir(), 'court-shots-'));
mkdirSync(values.out, { recursive: true });
const chrome = spawn(CHROME, [
  ...['--headless=new', '--remote-debugging-port=0', `--user-data-dir=${profile}`],
  ...['--window-size=1500,1100', '--mute-audio', '--no-first-run'],
  ...['--disable-background-timer-throttling', '--disable-renderer-backgrounding', 'about:blank'],
]);

// A run that is cut short would leave its Chrome behind, taking memory until someone finds it.
process.on('exit', () => chrome.kill());
for (const signal of ['SIGINT', 'SIGTERM', 'SIGHUP']) {
  process.on(signal, () => process.exit(1));
}

function browserAddress() {
  return new Promise((resolve) => {
    let said = '';
    chrome.stderr.on('data', (data) => {
      said += data;
      const found = said.match(/ws:\/\/\S+/);
      if (found) {
        resolve(found[0]);
      }
    });
  });
}

async function openPage() {
  const { host } = new URL(await browserAddress());
  const pages = await (await fetch(`http://${host}/json`)).json();
  const socket = new WebSocket(pages.find((one) => one.type === 'page').webSocketDebuggerUrl);
  await new Promise((done) => socket.addEventListener('open', done));
  const waiting = new Map();
  let last = 0;
  socket.addEventListener('message', ({ data }) => {
    const { id, result, error } = JSON.parse(data);
    waiting.get(id)?.(result ?? { error });
    waiting.delete(id);
  });

  return (method, params = {}) =>
    new Promise((done) => {
      waiting.set(++last, done);
      socket.send(JSON.stringify({ id: last, method, params }));
    });
}

async function runIn(send, body) {
  const { result, exceptionDetails, error } = await send('Runtime.evaluate', {
    expression: `(async () => { ${body} })()`,
    awaitPromise: true,
    returnByValue: true,
  });
  if (exceptionDetails || error) {
    throw new Error(exceptionDetails?.exception?.description ?? JSON.stringify(error));
  }

  return result.value;
}

async function main() {
  const send = await openPage();
  await send('Page.enable');
  await send('Page.navigate', {
    url: `http://localhost:${values.port}/games/steel-and-dust-2/dev/tour/`,
  });
  await sleep(1500);
  await runIn(send, `await (${SETUP})('${values.hero}');`);

  const only = values.only.split(',').filter(Boolean);
  for (const [name, scene] of Object.entries(SCENES)) {
    if (only.length && !only.some((one) => name.startsWith(one))) {
      continue;
    }

    const scripted = JSON.stringify({ hero: Number(values.at), ...scene });
    const shots = await runIn(send, `return window.__court.playScene(${scripted});`);
    for (const { label, picture, state } of shots) {
      const file = `${name}-${label}.png`;
      writeFileSync(join(values.out, file), Buffer.from(picture.split(',')[1], 'base64'));
      console.log(file, JSON.stringify(state));
    }
  }
}

const failed = await main().catch((error) => error);
chrome.kill();
await sleep(300);
rmSync(profile, { recursive: true, force: true, maxRetries: 5 });
if (failed) {
  console.error(failed);
}

// a busy Chrome may leave its socket open, which would hold the script for good
process.exit(failed ? 1 : 0);
