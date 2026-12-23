// the empty court as the game itself lays it: all that stands on it, clear round it, with its two
// thickets (court-play.png) and without them (court-bare.png), as they are torn down in the fight.
// bm_scene_sanctuary_relit.py paints every light of the court onto those. A dev server must be
// running; from the worktree root:
//   node concepts/stages/beng-mealea/scripts/bm_scene_sanctuary_shot.mjs <out folder> [port]
import { spawn } from 'node:child_process';
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const CHROME = process.env.CHROME ?? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const [out, port = '9075'] = process.argv.slice(2);
const FLAGS = ['--headless=new', '--remote-debugging-port=0', '--mute-audio', '--no-first-run'];
const FILES = [
  ...['start-mission', 'timeline/ride-preview'].map((name) => `dev/tour/src/${name}.js`),
  ...['render/draw-world', 'render/painter', 'render/scene/backdrop'].map(
    (name) => `src/${name}.js`,
  ),
  'src/render/scene-loaded.js',
];

// both run in the page. The mission as it stands with nobody in the court and nothing in its air
async function empty({ files }) {
  const until = async (test) => {
    for (let i = 0; i < 900 && !test(); i++) {
      await new Promise((done) => setTimeout(done, 100));
    }
  };
  const held = () => globalThis.__steelAndDust;
  await until(() => held()?.view() && held().game.mode === 'title');
  const loaded = await Promise.all(files.map((file) => import(`/games/steel-and-dust-2/${file}`)));
  const use = Object.assign({}, ...loaded);
  const { missions, game } = held();
  const road = missions.find(({ theme }) => theme === 'bengMealea');
  use.startMission(held(), road.index, 'moss');
  await until(() => game.mode === 'play' && use.sceneLoaded(held().view(), game));

  const view = held().view();
  const zone = road.zones.at(-1);
  use.seekAlong(game, road, zone.left + 200);
  game.fighters = [];
  Object.assign(game, { crates: [], pickups: [], lures: [] });
  const backdrop = use.backdropFor(view, road.theme);
  const own = backdrop.zoneScenes.byName.sanctuary;
  Object.assign(own, { ambient: [], whileLit: [], phaseTwo: [], afterBoss: [] });
  const cameraX = Math.round(game.camera.x);
  globalThis.court = { use, view, scene: { game, cameraX } };
}

function shoot() {
  const { use, view, scene } = globalThis.court;
  const { game, cameraX } = scene;
  const canvas = globalThis.document.createElement('canvas');
  Object.assign(canvas, { width: 768, height: 432 });
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;
  context.setTransform(2, 0, 0, 2, -2 * cameraX, 0);
  use.drawWorld(use.createPainter(context, null), { game, view, cameraX, riders: false });

  const { fences } = game;
  const shown = canvas.toDataURL();
  game.fences = [];
  context.clearRect(cameraX, 0, 768, 432);
  use.drawWorld(use.createPainter(context, null), { game, view, cameraX, riders: false });
  game.fences = fences;

  return [shown, canvas.toDataURL()];
}

function startChrome() {
  const profile = mkdtempSync(join(tmpdir(), 'court-'));
  const chrome = spawn(CHROME, [...FLAGS, `--user-data-dir=${profile}`, 'about:blank']);
  const address = new Promise((resolve) => {
    let text = '';
    chrome.stderr.on('data', (data) => {
      text += data;
      const [found] = text.match(/ws:\/\/\S+/) ?? [];
      if (found) {
        resolve(found);
      }
    });
  });

  return { chrome, profile, address };
}

async function talkTo(address) {
  const pages = await (await fetch(`http://127.0.0.1:${new URL(address).port}/json`)).json();
  const socket = new WebSocket(pages.find(({ type }) => type === 'page').webSocketDebuggerUrl);
  await new Promise((resolve) => socket.addEventListener('open', resolve, { once: true }));
  const waiting = new Map();
  socket.addEventListener('message', ({ data }) => {
    const message = JSON.parse(data);
    waiting.get(message.id)?.(message);
  });

  let last = 0;

  return (method, params) =>
    new Promise((resolve) => {
      waiting.set(++last, resolve);
      socket.send(JSON.stringify({ id: last, method, params }));
    });
}

const { chrome, profile, address } = startChrome();
try {
  const send = await talkTo(await address);
  await send('Page.navigate', { url: `http://127.0.0.1:${port}/games/steel-and-dust-2/` });
  await new Promise((done) => setTimeout(done, 4000));
  const expression = `(${empty})(${JSON.stringify({ files: FILES })}).then(${shoot})`;
  const answer = await send('Runtime.evaluate', {
    expression,
    awaitPromise: true,
    returnByValue: true,
  });
  const { result, exceptionDetails } = answer.result;
  if (exceptionDetails) {
    throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
  }

  for (const [i, name] of ['court-play', 'court-bare'].entries()) {
    writeFileSync(join(out, `${name}.png`), Buffer.from(result.value[i].split(',')[1], 'base64'));
  }
} finally {
  chrome.kill();
  setTimeout(() => rmSync(profile, { recursive: true, force: true, maxRetries: 5 }), 500);
}
