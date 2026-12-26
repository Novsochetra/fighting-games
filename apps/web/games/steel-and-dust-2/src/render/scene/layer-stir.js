import { tileHash } from '../tiles/tile-cells.js';

// a crown's leaves stirring (`stir` of a layer: boxes [left, top, width, height] of its picture): its
// tufts are cut once into a few groups as the picture loads, and each group, on its own uneven beat,
// is laid a pixel aside and a pixel down over the still picture

const GROUPS = 3;
const TUFT = { width: 13, height: 9 };
const STEPS = [
  [0, 0],
  [1, 0],
  [1, 1],
  [0, 1],
];

// a tuft is a rounded lump, so no straight edge shows where it slides over its neighbours
const LUMP = [
  [2, 0, 9, 1],
  [1, 1, 11, 2],
  [0, 3, 13, 3],
  [1, 6, 11, 2],
  [3, 8, 7, 1],
];

function layTufts(context, { group, left, top, width, height }) {
  for (let row = 0; row * TUFT.height < height; row++) {
    for (let column = 0; column * TUFT.width < width; column++) {
      const hash = tileHash(left + column * 7, top + row * 5);
      if (hash % (GROUPS + 1) !== group) {
        continue;
      }

      const x = column * TUFT.width + (row % 2) * 6;
      const y = row * TUFT.height + (hash % 3);
      for (const [across, down, wide, tall] of LUMP) {
        context.fillRect(x + across, y + down, wide, tall);
      }
    }
  }
}

function cutGroup(loaders, image, { group, box }) {
  const [left, top, width, height] = box;
  const canvas = loaders.createCanvas(width, height);
  const context = canvas.getContext('2d');
  layTufts(context, { group, left, top, width, height });
  context.globalCompositeOperation = 'source-in';
  context.drawImage(image, left, top, width, height, 0, 0, width, height);

  return { canvas, left, top, seed: left * 0.37 + group * 2.1 };
}

export function cutTufts(loaders, { image, stir }) {
  return stir.flatMap((box) =>
    Array.from({ length: GROUPS }, (_, group) => cutGroup(loaders, image, { group, box })),
  );
}

export function stirStep(seed, tick) {
  const wind = Math.sin(tick / 61 + seed) + Math.sin(tick / 23 + seed * 1.7) * 0.7;

  return Math.max(0, Math.min(STEPS.length - 1, Math.floor(wind * 2.4)));
}

export function drawStir(context, { tufts }, { x, y, tick }) {
  for (const { canvas, left, top, seed } of tufts ?? []) {
    const [across, down] = STEPS[stirStep(seed, tick)];
    if (across || down) {
      context.drawImage(canvas, x + left + across, y + top + down);
    }
  }
}
