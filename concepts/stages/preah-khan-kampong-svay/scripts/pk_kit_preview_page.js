// runs in the page: the test map laid by the game's own strip drawer over a sky, with fighters on it.
// `kitPreview(spec)` answers with pictures as base64, by name
import {
  FIGHTERS,
  WIDTH,
  backs,
  feetOf,
  hollows,
  masses,
  terrainOf,
} from './pk_kit_preview_map.js';

const GAME = '/apps/web/games/steel-and-dust-2/';
const PAINT = `${GAME}assets/backdrops/preah-khan/`;
const [VIEW, SCREEN, ZOOM] = [216, 384, 3];

const loaded = (url) =>
  new Promise((resolve) => {
    const image = new globalThis.Image();
    image.onload = () => resolve(image);
    image.onerror = () => resolve(null);
    image.src = url;
  });

function canvasOf(width, height) {
  const canvas = globalThis.document.createElement('canvas');

  return Object.assign(canvas, { width, height });
}

const pen = (canvas) => Object.assign(canvas.getContext('2d'), { imageSmoothingEnabled: false });
const ready = (image) => (image ? { ready: true, image } : null);

async function lookOf(modules, { name, shade, back, depth }) {
  const pictures = ['kit', 'fill', 'fringe', 'mat'].map((part) =>
    loaded(`${PAINT}${part}-${name}.png`),
  );
  const [atlas, fill, fringe, mat] = await Promise.all(pictures);
  const shading = {
    shade: 'own',
    backTone: 'back',
    backShade: 0.45,
    depthShade: 1,
    depthMax: depth,
  };
  const kit = { atlas, fill: ready(fill), fringe: ready(fringe), mat: ready(mat), shading };
  const kits = { own: `#${shade}`, back: `#${back}` };

  return modules.stripLooks([kit], { color: kits.own, rim: kits.own, kits })[1];
}

async function drawSky(context, sky) {
  const image = await loaded(`/sky/${sky}.png`);
  for (let x = 0; image && x < WIDTH; x += SCREEN) {
    context.drawImage(image, x, 0, SCREEN, VIEW);
  }
}

async function drawFighters(context, zoom) {
  const sheets = {
    hero: await loaded(`${GAME}assets/sprites/hero/hero_idle.png`),
    raider: await loaded(`${GAME}assets/sprites/enemies/raider.png`),
  };
  for (const fighter of FIGHTERS) {
    const [x, y] = feetOf(fighter).map((at) => at * zoom);
    const image = sheets[fighter[0]];
    if (image) {
      const [width, height] = [64 * zoom, 40 * zoom];
      context.drawImage(image, 0, 0, 128, 80, x - width / 2, y - height + 2 * zoom, width, height);
    }
  }
}

async function drawerOf() {
  const files = ['strip-looks', 'strip-stretch', 'strip-backs'];
  const parts = files.map((file) => import(`${GAME}src/render/tiles/${file}.js`));

  return Object.assign({}, ...(await Promise.all(parts)));
}

// the game's drawer stops after every piece, to share its work out over the frames
const drawAll = (steps) => Array.from(steps).length;

const base64 = (canvas) => canvas.toDataURL('image/png').split(',')[1];

async function enlarged(ground, zoom, [from, width]) {
  const sheet = canvasOf(WIDTH * zoom, VIEW * zoom);
  pen(sheet).drawImage(ground, 0, 0, sheet.width, sheet.height);
  await drawFighters(pen(sheet), zoom);
  const out = canvasOf(width * zoom, VIEW * zoom);
  pen(out).drawImage(sheet, -from * zoom, 0);

  return base64(out);
}

globalThis.kitPreview = async (spec) => {
  const drawer = await drawerOf();
  const looks = [null, await lookOf(drawer, spec)];
  const ground = canvasOf(WIDTH, VIEW);
  await drawSky(pen(ground), spec.sky);

  const zone = { tiles: { materials: [], hollows, backs } };
  const laid = {
    ...{
      stretch: { from: 0, to: WIDTH, zone, materials: [], shading: {} },
      terrain: terrainOf(),
      masses,
      looks,
    },
    ...{ height: VIEW, tiles: { createCanvas: canvasOf, backs: {} } },
  };
  drawAll(drawer.stripBackSteps(pen(ground), laid));
  drawAll(drawer.stripStretchSteps(pen(ground), laid));

  const pictures = { x1: await enlarged(ground, 1, [0, WIDTH]) };
  for (let screen = 0; screen * SCREEN < WIDTH; screen++) {
    pictures[`x3-${screen + 1}`] = await enlarged(ground, ZOOM, [screen * SCREEN, SCREEN]);
  }

  return pictures;
};
