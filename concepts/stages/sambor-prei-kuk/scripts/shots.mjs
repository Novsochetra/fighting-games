// real frames of any zone from headless Chrome, with no packages, off a running `npm run dev`:
//   node shots.mjs --port 8985 --mission banteaySrei --at 0:200,1:576:90,1:1302:1 --out <folder>
// every option is in ../notes/tests-and-tools.md
import { spawn } from 'node:child_process';
import { mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { setTimeout as sleep } from 'node:timers/promises';
import { parseArgs } from 'node:util';
import { holdFrames, loadShots, picture, pose, pump } from './shots-in-page.mjs';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const FLAGS = ['--headless=new', '--mute-audio', '--no-first-run', '--remote-debugging-port=0'];
const SCREENS = {
  desk: { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false },
  phone: { width: 844, height: 390, deviceScaleFactor: 2, mobile: true },
};
const ANSWERED = { awaitPromise: true, returnByValue: true };
const DEFAULTS = {
  ...{ port: '8985', mission: 'banteaySrei', hero: 'moss', at: '', foes: false, every: '384' },
  ...{ ticks: '40', frames: '1', step: '6', screens: 'desk,phone', out: `${tmpdir()}/sd-shots` },
};
const GAME = '/games/steel-and-dust-2/';
const TOUR = ['start-mission.js', 'timeline/ride-preview.js'].map((file) => `dev/tour/src/${file}`);
const MODULES = [...TOUR, 'src/sim/stage/flow.js'].map((file) => `${GAME}${file}`);

async function until(look) {
  for (let i = 0; i < 600; i++) {
    const found = await look();
    if (found) {
      return found;
    }

    await sleep(50);
  }

  throw new Error(`Gave up waiting for ${look}`);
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
      throw new Error(`${method}: ${JSON.stringify(exceptionDetails).slice(0, 600)}`);
    }

    // what a page's expression came to, or the browser's own answer
    return result.result?.value ?? result;
  };
}

async function openGame(tab, { port, ...options }, screen) {
  const run = (expression) => tab('Runtime.evaluate', { ...ANSWERED, expression });
  const call = (work, ...values) => run(`${work.name}(${JSON.stringify(values).slice(1, -1)})`);

  await tab('Page.enable');
  await tab('Emulation.setDeviceMetricsOverride', screen);
  await tab('Emulation.setTouchEmulationEnabled', { enabled: screen.mobile, maxTouchPoints: 5 });
  await tab('Page.addScriptToEvaluateOnNewDocument', { source: `(${holdFrames})()` });
  await tab('Page.navigate', { url: `http://localhost:${port}${GAME}?missions=all` });
  await until(() => run('!!globalThis.shots && !!globalThis.__steelAndDust?.view()'));

  await run([loadShots, pump, pose, picture].join('\n'));
  const widths = await call(loadShots, { modules: MODULES, ...options });
  // the clock runs once the road's art is in
  await until(() => run('shots.game.playTime > 30'));

  await run('Object.assign(shots.hold, { held: true, now: performance.now() })');
  // the frame already asked for joins the held ones
  await sleep(200);

  return { call, widths };
}

// `zone:x` or `zone:x:ticks`, x from the zone's left wall; with no `at`, all of every zone and ride
function shotsOf({ at, every, ticks }, widths) {
  const spotsIn = (width) => Array.from({ length: Math.ceil(width / every) }, (_, i) => i * every);
  const sweep = widths.flatMap((width, zone) => spotsIn(width).map((x) => [zone, x + 160]));
  const asked = at.split(',').map((spot) => spot.split(':').map(Number));

  return (at ? asked : sweep).map(([zone, x, own = Number(ticks)]) => ({ zone, x, ticks: own }));
}

async function shootScreen(browserPort, options, name) {
  const tab = await openTab(browserPort);
  const { call, widths } = await openGame(tab, options, SCREENS[name]);
  const save = (file, data) => writeFile(`${options.out}/${file}.png`, data, 'base64');
  for (const shot of shotsOf(options, widths)) {
    const spot = `${name}-z${shot.zone}-x${shot.x}-t${shot.ticks}`;
    console.log(`${spot}: camera, hero x and y`, await call(pose, shot, options.foes));
    for (let i = 0; i < Number(options.frames); i++) {
      await call(pump, shot.zone, i && Number(options.step), options.foes);
      if (name === 'phone') {
        await save(`${spot}-f${i}`, (await tab('Page.captureScreenshot')).data);
      } else {
        await save(`${spot}-f${i}-1x`, await call(picture, 1));
        await save(`${spot}-f${i}-3x`, await call(picture, 3));
      }
    }
  }
}

const asOption = ([name, value]) => [name, { type: typeof value, default: value }];
const defaults = Object.entries(DEFAULTS).map(asOption);
const { values } = parseArgs({ options: Object.fromEntries(defaults) });
const profile = await mkdtemp(`${tmpdir()}/sd-shots-`);
const chrome = spawn(CHROME, [...FLAGS, `--user-data-dir=${profile}`], { stdio: 'ignore' });
const portFile = `${profile}/DevToolsActivePort`;
const [browserPort] = (await until(() => readFile(portFile, 'utf8').catch(() => ''))).split('\n');
await mkdir(values.out, { recursive: true });
try {
  // one after another: only the tab in front gets animation frames
  for (const name of values.screens.split(',')) {
    await shootScreen(browserPort, values, name);
  }
} finally {
  await new Promise((resolve) => chrome.once('exit', resolve).kill());
  await rm(profile, { recursive: true, force: true, maxRetries: 9 });
}
