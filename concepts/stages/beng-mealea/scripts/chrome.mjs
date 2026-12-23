// headless Chrome over its DevTools socket, with Node 22's own WebSocket and no packages
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FLAGS = ['--headless=new', '--remote-debugging-port=0', '--mute-audio', '--no-first-run'];
// a page Chrome thinks is in the background gets its timers and frames slowed down
const AWAKE = ['--disable-background-timer-throttling', '--disable-renderer-backgrounding'];

export function startChrome() {
  const profile = mkdtempSync(join(tmpdir(), 'shot-'));
  const own = [`--user-data-dir=${profile}`, '--window-size=1280,800', 'about:blank'];
  const chrome = spawn(CHROME, [...FLAGS, ...AWAKE, ...own]);
  const socketUrl = new Promise((resolve, reject) => {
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

  return { chrome, profile, socketUrl };
}

export async function connect(socketUrl) {
  const port = new URL(socketUrl).port;
  const pages = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
  const socket = new WebSocket(pages.find((page) => page.type === 'page').webSocketDebuggerUrl);
  await new Promise((resolve) => socket.addEventListener('open', resolve, { once: true }));
  const waiting = new Map();
  socket.addEventListener('message', ({ data }) => {
    const message = JSON.parse(data);
    waiting.get(message.id)?.(message);
  });

  let lastId = 0;
  const send = (method, params = {}) =>
    new Promise((resolve) => {
      waiting.set(++lastId, resolve);
      socket.send(JSON.stringify({ id: lastId, method, params }));
    });

  return { socket, send };
}

// Chrome writes its profile until it is gone, so the folder goes only after it
export async function closeChrome(chrome, profile) {
  if (chrome.exitCode === null && chrome.signalCode === null) {
    const gone = new Promise((resolve) => chrome.once('exit', resolve));
    chrome.kill();
    const force = setTimeout(() => chrome.kill('SIGKILL'), 5000);
    await gone;
    clearTimeout(force);
  }

  rmSync(profile, { recursive: true, force: true, maxRetries: 10, retryDelay: 200 });
}

// a run stopped half way (a time limit, Ctrl C) must not leave its Chrome behind
export function closeWhenStopped(chrome, profile) {
  for (const signal of ['SIGINT', 'SIGTERM', 'SIGHUP']) {
    process.once(signal, () => closeChrome(chrome, profile).finally(() => process.exit(1)));
  }
}
