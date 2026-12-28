import { spawn } from 'node:child_process';
import { mkdtemp, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import path from 'node:path';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
// a page Chrome takes to be in the background has its timers slowed down
const FLAGS = [
  '--headless=new',
  '--remote-debugging-port=0',
  '--mute-audio',
  '--no-first-run',
  '--hide-scrollbars',
  '--disable-background-timer-throttling',
  '--disable-renderer-backgrounding',
  '--force-color-profile=srgb',
  '--window-size=1280,800',
];
const START_MS = 20_000;
const LOOK_MS = 100;
const OPEN_TRIES = 600;

function socketAddressOf(chrome) {
  return new Promise((resolve, reject) => {
    let text = '';
    chrome.stderr.on('data', (chunk) => {
      text += chunk;
      const [address] = text.match(/ws:\/\/\S+/) ?? [];
      if (address) {
        resolve(address);
      }
    });
    chrome.on('error', () => reject(new Error(`Chrome is not at ${CHROME} (set CHROME).`)));
    setTimeout(() => reject(new Error(`Chrome did not start.\n${text}`)), START_MS).unref();
  });
}

async function connectToPage(browserAddress) {
  const { port } = new URL(browserAddress);
  const targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
  const page = targets.find((target) => target.type === 'page');

  const socket = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    socket.addEventListener('open', resolve, { once: true });
    socket.addEventListener('error', () => reject(new Error('Chrome hung up.')), { once: true });
  });

  return socket;
}

function senderFor(socket) {
  const waiting = new Map();
  let lastId = 0;

  socket.addEventListener('message', ({ data }) => {
    const message = JSON.parse(data);
    waiting.get(message.id)?.resolve(message);
    waiting.delete(message.id);
  });

  socket.addEventListener('close', () =>
    waiting.forEach(({ reject }) => reject(new Error('Chrome closed before it was done.'))),
  );

  return (method, params = {}) =>
    new Promise((resolve, reject) => {
      lastId++;
      waiting.set(lastId, { resolve, reject });
      socket.send(JSON.stringify({ id: lastId, method, params }));
    });
}

async function evaluate(send, expression) {
  const params = { expression, awaitPromise: true, returnByValue: true };
  const { result, error } = await send('Runtime.evaluate', params);
  if (error || result.exceptionDetails) {
    const thrown = result?.exceptionDetails;
    const [said] = (error?.message ?? thrown.exception?.description ?? thrown.text).split('\n');
    throw new Error(said.replace(/^Error: /, ''));
  }

  return result.result.value;
}

async function openPage(send, address, isReady) {
  const { result } = await send('Page.navigate', { url: address });
  if (result?.errorText) {
    throw new Error(`Nothing answers at ${address} (npm run dev).`);
  }

  for (let i = 0; i < OPEN_TRIES; i++) {
    // an evaluate sent while the page still changes dies with the old document
    if (await evaluate(send, isReady).catch(() => false)) {
      return;
    }

    await new Promise((resolve) => setTimeout(resolve, LOOK_MS));
  }

  throw new Error(`${address} did not open.`);
}

function removeProfile(chrome, profile) {
  // Chrome's helpers may write there a little longer than it lives; a folder left behind is in the
  // system's temporary one, and no reason to stop the dev server that ran the scan
  const options = { recursive: true, force: true, maxRetries: 10, retryDelay: 200 };
  chrome.once('exit', () => rm(profile, options).catch(() => {}));
  chrome.kill();
}

// Chrome without a window over its own DevTools socket, so nothing has to be installed; `run` gets a
// function that calls one in the page by its name, with what it takes, and hands back what it returns
export async function withPage({ address, isReady }, run) {
  const profile = await mkdtemp(path.join(tmpdir(), 'scene-scan-'));
  const chrome = spawn(CHROME, [...FLAGS, `--user-data-dir=${profile}`, 'about:blank']);
  try {
    const socket = await connectToPage(await socketAddressOf(chrome));
    const send = senderFor(socket);

    await openPage(send, address, isReady);
    const result = await run((name, input) => evaluate(send, `${name}(${JSON.stringify(input)})`));

    socket.close();

    return result;
  } finally {
    removeProfile(chrome, profile);
  }
}
