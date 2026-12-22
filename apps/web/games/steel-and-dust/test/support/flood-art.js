import { MARKS, RUSH, SHEET, STRIPS } from '../../src/render/scene/flood/water-sheet.js';

// a context that keeps what is drawn on it, each picture by its name
export function sketchContext(transform = { a: 2, e: 0, f: 0 }) {
  const drawn = [];
  const path = { left: 0, top: 0, rects: [] };
  const context = {
    drawn,
    canvas: { name: 'screen', width: 768, height: 432 },
    globalAlpha: 1,
    getTransform: () => transform,

    drawImage: (image, ...at) =>
      drawn.push({ name: image.name, at, alpha: context.globalAlpha, blend: context.blend }),

    createPattern: ({ name }) => ({ name }),

    translate: (x, y) => {
      path.left += x;
      path.top += y;
    },

    beginPath: () => {
      path.rects = [];
    },

    rect: (x, y, width, height) =>
      path.rects.push({ x: path.left + x, y: path.top + y, width, height, from: x }),

    fill: () =>
      drawn.push({ name: context.fillStyle.name, rects: path.rects, alpha: context.globalAlpha }),

    setTransform: () => {},
    fillRect: (...at) => drawn.push({ name: 'rect', at }),
  };

  return Object.defineProperty(context, 'globalCompositeOperation', {
    get: () => context.blend,

    set: (blend) => {
      context.blend = blend;
    },
  });
}

const picture = (name, width, height) => ({ ready: true, image: { name, width, height } });

const waterOf = (look) => picture(`water-${look}`, SHEET.width, SHEET.height);

// every picture of a road's flood as if it had loaded, with a water for each of `looks`
export function floodArt(looks = ['canal', 'village']) {
  const glass = sketchContext();

  return {
    looks: Object.fromEntries(looks.map((look) => [look, waterOf(look)])),
    mirror: picture('mask', 512, 28),
    wet: picture('wet', 512, 10),
    standing: picture('standing', 176, 96),
    glass: null,
    kept: null,
    createCanvas: () => ({ name: 'glass', getContext: () => glass }),
    drawnOnGlass: glass.drawn,
  };
}

const PLACES = [
  ...Object.entries(STRIPS).map(([name, [top, rows, frames]]) => [name, top, rows * frames]),
  ...Object.entries(MARKS).map(([name, [top, width, rows, frames]]) => [
    name,
    top,
    rows * Math.ceil((width * frames) / SHEET.width),
  ]),
  ['rush', RUSH.top, RUSH.height * RUSH.frames],
];

// which part of a water's sheet a blit took, or the picture's own name when it is no water
export const partOf = ({ name, at }) =>
  name.startsWith('water-')
    ? PLACES.find(([, top, rows]) => at[1] >= top && at[1] < top + rows)?.[0]
    : name;

export const namesOf = (context) => context.drawn.map(partOf);

export const drawnParts = (context, part) => context.drawn.filter((blit) => partOf(blit) === part);
