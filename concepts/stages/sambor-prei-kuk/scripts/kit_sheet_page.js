// runs in the page: the test map laid by the game's own strip drawer, with fighters in front and the
// zone's own scenery behind. `kitSheet(options)` answers with the picture as base64
import {
  FIGHTERS,
  WIDTH,
  backs,
  feetOf,
  hollows,
  masses,
  materials,
  terrainOf,
} from './kit_sheet_map.js';

const GAME = '/apps/web/games/steel-and-dust-2/';
const PAINT = `${GAME}assets/backdrops/sambor-prei-kuk/`;
const VIEW = 216;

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

async function lookOf(modules, { name, shading, shade, shades }) {
  const parts = ['kit', 'fill', 'fringe', 'top'];
  const pictures = await Promise.all(parts.map((part) => loaded(`${PAINT}${part}-${name}.png`)));
  const [atlas, fill, fringe, tops] = pictures;
  const ready = (image) => (image ? { ready: true, image } : null);
  const kit = { atlas, fill: ready(fill), fringe: ready(fringe), tops: ready(tops), shading };

  return modules.stripLooks([kit], { color: shade, rim: shade, kits: { ...shades } })[1];
}

async function drawScenery(context, layers) {
  for (const [file, y, alpha = 1] of layers) {
    const image = await loaded(PAINT + file);
    context.globalAlpha = alpha;
    for (let x = 0; image && x < WIDTH; x += image.width) {
      context.drawImage(image, x, y);
    }
  }

  context.globalAlpha = 1;
}

async function drawFighters(context) {
  const enemies = `${GAME}assets/sprites/enemies/`;
  const sheets = {
    hero: { image: await loaded(`${GAME}assets/sprites/hero/hero_idle.png`), size: [128, 80] },
    raider: { image: await loaded(`${enemies}raider.png`), size: [128, 80] },
    hodman: { image: await loaded(`${enemies}hodman.png`), size: [128, 128] },
  };
  for (const fighter of FIGHTERS) {
    const { image, size } = sheets[fighter[0]].image ? sheets[fighter[0]] : sheets.raider;
    const [width, height] = size;
    const [x, y] = feetOf(fighter);
    context.drawImage(image, 0, 0, width, height, x - width / 2, y - height, width, height);
  }
}

async function drawerOf() {
  const files = ['strip-looks', 'strip-stretch', 'strip-backs'];
  const parts = files.map((file) => import(`${GAME}src/render/tiles/${file}.js`));

  return Object.assign({}, ...(await Promise.all(parts)));
}

globalThis.kitSheet = async ({ kits, scenery }) => {
  const drawer = await drawerOf();
  const looks = [null, ...(await Promise.all(kits.map((kit) => lookOf(drawer, kit))))];
  const ground = canvasOf(WIDTH, VIEW);
  await drawScenery(pen(ground), scenery);

  const zone = { tiles: { materials, hollows, backs } };
  const laid = {
    ...{ stretch: { from: 0, to: WIDTH, zone, materials }, terrain: terrainOf(), masses, looks },
    ...{ height: 272, tiles: { createCanvas: canvasOf, backs: {} } },
  };
  drawer.drawStripBacks(pen(ground), laid);
  drawer.drawStripStretch(pen(ground), laid);

  const out = canvasOf(WIDTH * 2, VIEW * 2);
  pen(out).drawImage(ground, 0, 0, WIDTH * 2, VIEW * 2);
  await drawFighters(pen(out));

  return out.toDataURL('image/png').split(',')[1];
};
