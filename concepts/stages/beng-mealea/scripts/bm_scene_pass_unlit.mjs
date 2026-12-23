// the passages as the game lays them with every lamp out and nobody there: the wall, the ground and all that
// stands on it, in the zone's gloom, and the same with what sways in it (`pass-swaying.png`), and where every
// piece of it stands (`pass-placed.json`). bm_scene_pass_lamps.py works out from them what each lamp makes of it.
// A dev server must be running; from the worktree root:
//   node concepts/stages/beng-mealea/scripts/bm_scene_pass_unlit.mjs [port]
import { writeFileSync } from 'node:fs';
import { closeChrome, closeWhenStopped, connect, startChrome } from './chrome.mjs';

const [port = '9075'] = process.argv.slice(2);
const sheetOf = (name) => new URL(`../sheets/${name}`, import.meta.url);
const SHOTS = ['pass-unlit', 'pass-swaying'];
const FILES = [
  ...['start-mission', 'timeline/ride-preview'].map((name) => `dev/tour/src/${name}.js`),
  ...['draw-world', 'painter', 'scene/backdrop', 'scene-loaded'].map(
    (name) => `src/render/${name}.js`,
  ),
  ...['tile-dress', 'tile-stretches'].map((name) => `src/render/tiles/${name}.js`),
];

// all three run in the page. The zone with nobody in it and nothing in its air but its gloom
async function empty({ files, swaying }) {
  const until = async (test) => {
    for (let i = 0; i < 900 && !test(); i++) {
      await new Promise((done) => setTimeout(done, 100));
    }
  };
  const held = () => globalThis.__steelAndDust;
  await until(() => globalThis.passages || (held()?.view() && held().game.mode === 'title'));
  const loaded = await Promise.all(files.map((file) => import(`/games/steel-and-dust-2/${file}`)));
  const use = Object.assign({}, ...loaded);
  const { missions, game } = held();
  const road = missions.find(({ theme }) => theme === 'bengMealea');
  use.startMission(held(), road.index, 'moss');
  await until(() => game.mode === 'play' && use.sceneLoaded(held().view(), game));

  const zone = road.zones.find(({ scene }) => scene === 'passages');
  use.seekAlong(game, road, zone.left + 400);
  const gone = ['fighters', 'crates', 'pickups', 'lures', 'fences', 'breakables', 'covers'];
  Object.assign(game, Object.fromEntries(gone.map((key) => [key, []])), {
    fallingBlocks: [],
    timberProps: [],
  });
  const { zoneScenes, tiles } = use.backdropFor(held().view(), road.theme);
  const { byName } = zoneScenes;
  // what moves is not there a moment later, and the light that was worked out for it would be
  const moves = ({ name }) => tiles.dress[name]?.frames?.length || tiles.dress[name]?.bolts;
  zone.wholeDress ??= zone.tiles.dress;
  zone.tiles.dress = zone.wholeDress.filter(
    (piece) => !moves(piece) || (swaying && !tiles.dress[piece.name].bolts),
  );
  const [{ loops, ...gloom }] = byName.passages.ambient;
  Object.assign(byName.passages, { ambient: [{ ...gloom, loops: loops.slice(0, 1) }] });
  globalThis.passages = { use, view: held().view(), game, zone, tiles };
}

async function shoot() {
  const { use, view, game, zone } = globalThis.passages;
  const canvasOf = (width, height) => {
    const canvas = Object.assign(globalThis.document.createElement('canvas'), { width, height });
    const context = canvas.getContext('2d');
    context.imageSmoothingEnabled = false;

    return { canvas, context };
  };
  const wall = new globalThis.Image();
  wall.src = '/games/steel-and-dust-2/assets/backdrops/beng-mealea/pass-wall.png';
  await wall.decode();

  const whole = canvasOf(1152, 216);
  for (let x = 0; x < 1152; x += 256) {
    const { canvas, context } = canvasOf(384, 216);
    const cameraX = zone.left + x;
    context.drawImage(wall, -150 - x, -8);
    context.translate(-cameraX, 0);
    use.drawWorld(use.createPainter(context, null), { game, view, cameraX, riders: false });
    whole.context.drawImage(canvas, 0, 0, 256, 216, x, 0, 256, 216);
  }

  return whole.canvas.toDataURL();
}

// every still piece and deck in the order they are drawn: its picture, its left edge, its top row, and whether
// it stands behind the ground
function placed() {
  const { use, game, zone, tiles } = globalThis.passages;
  const { terrain } = game;
  const masses = use.undersidesOf(zone, [
    ...zone.tiles.blocks,
    ...use.tilePlatforms(terrain, { from: zone.left, to: zone.right }),
  ]);
  const fileOf = ({ image }) => image.src.split('beng-mealea/')[1].split('?')[0];
  const dress = zone.tiles.dress
    .map((piece) => use.placeHanger(piece, { terrain, masses, pieces: tiles.dress }))
    .filter(Boolean)
    .map(({ art, left, top, behind }) => [fileOf(art), left - zone.left, top, behind]);
  const decks = terrain.platforms
    .filter(({ kind, x }) => tiles.decks[kind]?.ready && x >= zone.left && x < zone.right)
    .map((deck) => {
      const art = tiles.decks[deck.kind];
      const left = Math.round(deck.x + (deck.width - art.image.width) / 2) - zone.left;

      return [fileOf(art), left, deck.y - art.walk, false];
    });

  return JSON.stringify([...dress, ...decks]);
}

const { chrome, profile, socketUrl } = startChrome();
closeWhenStopped(chrome, profile);
try {
  const { socket, send } = await connect(await socketUrl);
  const inPage = async (expression) => {
    const params = { expression, awaitPromise: true, returnByValue: true };
    const { result, exceptionDetails } = (await send('Runtime.evaluate', params)).result;
    if (exceptionDetails) {
      throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
    }

    return result.value;
  };
  await send('Page.navigate', { url: `http://127.0.0.1:${port}/games/steel-and-dust-2/` });
  await new Promise((done) => setTimeout(done, 4000));
  for (const [i, name] of SHOTS.entries()) {
    const look = JSON.stringify({ files: FILES, swaying: i === 1 });
    const data = await inPage(`(${empty})(${look}).then(${shoot})`);
    writeFileSync(sheetOf(`${name}.png`), Buffer.from(data.split(',')[1], 'base64'));
    if (i === 0) {
      writeFileSync(sheetOf('pass-placed.json'), `${await inPage(`(${placed})()`)}\n`);
    }
  }

  socket.close();
} finally {
  await closeChrome(chrome, profile);
}
