// pictures of the real game at given road spots, from headless Chrome over its DevTools socket, with
// Node 22's own WebSocket and no packages; a dev server must be running:
//   node shot.mjs --port 9075 --mission bengMealea --at 0:200,2:400:1 [--foes] [--hero moss] [--out dir]
// --at is zone:x[:ticks], x from the zone's left wall; an x past the zone's right wall (by up to 300)
// is that far into the zone's ride. Each shot starts the road afresh on the same random numbers
import { mkdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { parseArgs } from 'node:util';
import { closeChrome, closeWhenStopped, connect, startChrome } from './chrome.mjs';

const DEFAULTS = { port: '9075', mission: 'banteaySrei', at: '0:200', ticks: '40', hero: 'moss' };
const STRINGS = Object.entries({ ...DEFAULTS, out: 'shots' }).map(([name, value]) => [
  name,
  { type: 'string', default: value },
]);
const OPTIONS = { ...Object.fromEntries(STRINGS), foes: { type: 'boolean', default: false } };
const { values: args } = parseArgs({ options: OPTIONS });
const TOUR = ['start-mission', 'timeline/ride-preview'].map((name) => `dev/tour/src/${name}.js`);
const GAME = [
  'sim/tick',
  'sim/hazards/boat-motion',
  'render/render-frame',
  'render/scene-loaded',
].map((name) => `src/${name}.js`);

// runs in the page: waits for the title, starts the mission as the tour does and for its road to load
async function setUp({ modules, mission, hero }) {
  const until = async (test) => {
    for (let i = 0; i < 900 && !test(); i++) {
      await new Promise((done) => setTimeout(done, 100));
    }

    if (!test()) {
      throw new Error(`waited too long for ${test}`);
    }
  };

  await until(
    () => globalThis.__steelAndDust?.view() && globalThis.__steelAndDust.game.mode === 'title',
  );
  const loaded = await Promise.all(
    modules.map((file) => import(`/games/steel-and-dust-2/${file}`)),
  );
  const handle = globalThis.__steelAndDust;
  const road = handle.missions.find((one) => one.theme === mission) ?? handle.missions[mission - 1];
  globalThis.shot = Object.assign({ handle, road }, ...loaded);
  globalThis.shot.startMission(handle, road.index, hero);
  await until(
    () => handle.game.mode === 'play' && globalThis.shot.sceneLoaded(handle.view(), handle.game),
  );

  return road.zones.map((zone) => [zone.label, zone.left, zone.right, zone.exit?.kind ?? null]);
}

// runs in the page, all in one go so the game's own frame loop cannot tick or draw in between
function takeShot({ zone, x, ticks, foes }) {
  const { handle, road, seekAlong, runTick, renderFrame, sail } = globalThis.shot;
  const { game } = handle;

  let seed = 1;
  Math.random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const { left, right } = road.zones[zone];
  seekAlong(game, road, left + x);
  // the seek may put the camera past the zone's right wall, which the game itself never does
  if (left + x <= right) {
    game.camera.x = Math.min(game.camera.x, right - 384);
  }

  // the seek leaves a raft at its stage, screens behind the hero its raiders come for
  const raft = foes && game.boats.find((boat) => boat.mooring);
  if (raft) {
    const along = Math.min(left + x - 80, raft.mooring) - raft.x;
    sail(game, raft, Math.max(0, along), () => false);
  }

  const clear = () => {
    game.fighters = game.fighters.filter((fighter) => fighter.side !== 'enemy');
    Object.assign(game, { banner: null, arena: null, hint: null });
    game.stage.spawnQueue = [];
  };

  const { io } = game;
  game.io = { ...io, sfx: () => {} };
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    game.tickCount++;
    runTick(game);
    if (!foes) {
      clear();
    }
  }

  game.io = io;
  // the reveal at a mission's start counts down by drawn frames, and the game's loop draws none here
  game.fadeIn = 0;
  renderFrame(game, handle.view());
  const hero = [game.player.x, game.player.y].map(Math.round);
  const data = globalThis.document.getElementById('game').toDataURL();

  return { camera: Math.round(game.camera.x), hero, zone: game.stage.zoneIndex, data };
}

// calls one of the page functions above with its arguments and hands back what it returns
async function inPage(send, call, input) {
  const expression = `(${call})(${JSON.stringify(input)})`;
  const params = { expression, awaitPromise: true, returnByValue: true };
  const { result, exceptionDetails } = (await send('Runtime.evaluate', params)).result;
  if (exceptionDetails) {
    throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
  }

  return result.value;
}

// an evaluate sent while the page is still navigating dies with the old document
async function openGame(send) {
  await send('Page.navigate', { url: `http://127.0.0.1:${args.port}/games/steel-and-dust-2/` });
  const ready = () =>
    globalThis.document.readyState === 'complete' && globalThis.location.pathname.includes('steel');
  for (let i = 0; i < 300 && !(await inPage(send, ready).catch(() => false)); i++) {
    await new Promise((done) => setTimeout(done, 100));
  }
}

async function shoot(send, spot) {
  const [zone, x, ticks = Number(args.ticks)] = spot.split(':').map(Number);
  const { data, ...where } = await inPage(send, takeShot, { zone, x, ticks, foes: args.foes });
  const file = join(args.out, `z${zone}-x${x}-t${ticks}.png`);
  writeFileSync(file, Buffer.from(data.split(',')[1], 'base64'));
  console.log(file, JSON.stringify(where));
}

async function main() {
  const { chrome, profile, socketUrl } = startChrome();
  closeWhenStopped(chrome, profile);
  try {
    const { socket, send } = await connect(await socketUrl);
    await openGame(send);
    const zones = await inPage(send, setUp, { modules: [...TOUR, ...GAME], ...args });
    console.log(JSON.stringify(zones));
    mkdirSync(args.out, { recursive: true });
    for (const spot of args.at.split(',')) {
      await shoot(send, spot);
    }

    socket.close();
  } finally {
    await closeChrome(chrome, profile);
  }
}

await main();
