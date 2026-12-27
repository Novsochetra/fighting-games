// The headless Chrome that `shoot.mjs` looks through: one page, spoken to over its debugging socket.
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const profile = mkdtempSync(join(tmpdir(), 'shoot-'));

const chrome = spawn(CHROME, [
  '--headless=new',
  '--remote-debugging-port=0',
  `--user-data-dir=${profile}`,
  '--window-size=1500,1100',
  '--mute-audio',
  '--no-first-run',
  '--disable-background-timer-throttling',
  '--disable-renderer-backgrounding',
  'about:blank',
]);

// A run that is cut short would leave its Chrome behind, taking memory until someone finds it.
process.on('exit', () => chrome.kill());
for (const signal of ['SIGINT', 'SIGTERM', 'SIGHUP']) {
  process.on(signal, () => process.exit(1));
}

const browserUrl = await new Promise((resolve, reject) => {
  let text = '';
  chrome.stderr.on('data', (data) => {
    text += data;
    const found = text.match(/ws:\/\/\S+/);
    if (found) {
      resolve(found[0]);
    }
  });
  setTimeout(() => reject(new Error(`Chrome did not start\n${text}`)), 20000);
});

const debugPort = new URL(browserUrl).port;
const pages = await (await fetch(`http://127.0.0.1:${debugPort}/json`)).json();
const socket = new WebSocket(pages.find((page) => page.type === 'page').webSocketDebuggerUrl);
await new Promise((resolve) => socket.addEventListener('open', resolve, { once: true }));

let lastId = 0;
const waiting = new Map();
export const problems = [];
socket.addEventListener('message', ({ data }) => {
  const message = JSON.parse(data);
  waiting.get(message.id)?.(message);
  waiting.delete(message.id);
  if (message.method === 'Runtime.exceptionThrown') {
    const { exceptionDetails } = message.params;
    problems.push(exceptionDetails.exception?.description ?? exceptionDetails.text);
  }

  if (message.method === 'Network.responseReceived' && message.params.response.status >= 400) {
    problems.push(`${message.params.response.status} ${message.params.response.url}`);
  }
});

export const send = (method, params = {}) =>
  new Promise((resolve) => {
    const id = ++lastId;
    waiting.set(id, resolve);
    socket.send(JSON.stringify({ id, method, params }));
  });

export async function run(expression) {
  const { result } = await send('Runtime.evaluate', {
    expression: `(async () => { ${expression} })()`,
    awaitPromise: true,
    returnByValue: true,
  });
  if (result.exceptionDetails) {
    throw new Error(result.exceptionDetails.exception?.description ?? 'page error');
  }

  return result.result.value;
}

export function stop(code) {
  chrome.kill();
  setTimeout(() => {
    rmSync(profile, { recursive: true, force: true, maxRetries: 5 });
    process.exit(code);
  }, 300);
}
