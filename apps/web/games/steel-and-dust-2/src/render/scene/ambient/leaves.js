import { VIEW_HEIGHT } from '../../../config.js';
import { shadeColor } from '../../../lib/color.js';
import { drawFx } from './fx-sprite.js';
import { CYCLE_WIDTH, TAU, isOnScreen, scrollX, trait, twoFrame, wrapX } from './motion.js';

const SALT = 7000;
const FALL_SPAN = VIEW_HEIGHT + 8;
// a leaf drawn as one (`shapes`): broad, long and narrow, curled, each lying open and then on edge,
// as [x, y, width, height] of its body, the first of them in the light
const SHAPES = [
  [
    [
      [1, 0, 2, 1],
      [0, 1, 4, 1],
      [1, 2, 2, 1],
    ],
    [[0, 1, 4, 1]],
  ],
  [
    [
      [3, 0, 1, 1],
      [1, 1, 2, 1],
      [0, 2, 1, 1],
    ],
    [[0, 1, 3, 1]],
  ],
  [
    [
      [0, 0, 1, 2],
      [1, 1, 2, 1],
      [3, 0, 1, 1],
    ],
    [[1, 0, 1, 3]],
  ],
];
const SHAPE_WIDTH = 4;
// a petal is smaller and slant, so it never reads as a fleck of dust (`shapes: 'petals'`)
const PETALS = [
  [
    [
      [0, 0, 2, 1],
      [1, 1, 2, 1],
    ],
    [[1, 0, 1, 2]],
  ],
  [
    [
      [2, 0, 1, 1],
      [0, 1, 3, 1],
    ],
    [
      [1, 0, 2, 1],
      [1, 1, 1, 1],
    ],
  ],
];

const shapesOf = ({ shapes }) => (shapes === 'petals' ? PETALS : SHAPES);

function leafAt(i, { effect, tick, cameraX }) {
  const seed = i + SALT;
  const fall = 0.25 + trait(seed, 1) * 0.35;
  const swayRate = 0.02 + trait(seed, 2) * 0.03;
  const sway = Math.sin(tick * swayRate + trait(seed, 3) * TAU) * (2 + trait(seed, 4) * 4);
  const shapes = shapesOf(effect);
  const baseX = trait(seed, 0) * CYCLE_WIDTH + tick * (effect.wind ?? 0) + sway;

  return {
    x: scrollX(baseX, { cameraX, drift: effect.drift }),
    y: wrapX(trait(seed, 5) * FALL_SPAN + tick * fall, FALL_SPAN) - 4,
    frame: twoFrame(tick + seed * 3, 7 + Math.floor(trait(seed, 6) * 8)),
    shape: shapes[i % shapes.length],
    isFlipped: trait(seed, 7) > 0.5,
  };
}

// a leaf turns as it falls, a fleck of two by one; a road with bigger leaves (`fleck`) turns
// three by two, and one with chaff on the wind (`fleck: 'chaff'`) a few of those among the small
const LEAF = [2, 1];
const BIG = [3, 2];
const CRUMB = [1, 1];
const CHAFF = [BIG, CRUMB, LEAF, CRUMB, LEAF];

function sizeOf(fleck, i) {
  if (fleck === 'chaff') {
    return CHAFF[i % CHAFF.length];
  }

  return fleck ? BIG : LEAF;
}

function drawLeaf(painter, leaf, { shade, size }) {
  const [long, short] = size;
  const [width, height] = leaf.frame ? [short, long] : [long, short];
  painter.use(shade.body).rect(leaf.x, leaf.y, width, height);
  painter.use(shade.light).rect(leaf.x, leaf.y, 1, 1);
}

function drawShaped(painter, { x, y, frame, shape, isFlipped }, shade) {
  shape[frame].forEach(([left, top, width, height], index) => {
    const across = isFlipped ? SHAPE_WIDTH - left - width : left;
    painter.use(index === 0 ? shade.light : shade.body).rect(x + across, y + top, width, height);
  });
}

// how long a painted leaf keeps a side to us, and how far one is ahead of the next
const TURN = 7;
const AHEAD = 17;

// a road may let leaves painted for it fall (`pictures`, each a leaf frame by frame as it tumbles)
function drawPainted(painter, leaf, { frames, tick, i, sprites }) {
  const name = frames[Math.floor((tick + i * AHEAD) / TURN) % frames.length];

  return drawFx(painter, sprites, name, { x: leaf.x, y: leaf.y, blend: 'source-over' });
}

export function drawLeaves(painter, { effect, tick, cameraX, colors, sprites }) {
  const { pictures } = effect;
  const shades = colors.leaves.map((color) => ({ body: color, light: shadeColor(color, 0.35) }));
  for (let i = 0; i < effect.count; i++) {
    const leaf = leafAt(i, { effect, tick, cameraX });
    if (!isOnScreen(leaf.x, leaf.y, 2)) {
      continue;
    }

    const frames = pictures?.[i % pictures.length];
    if (frames && drawPainted(painter, leaf, { frames, tick, i, sprites })) {
      continue;
    }

    const shade = shades[i % shades.length];
    if (effect.shapes) {
      drawShaped(painter, leaf, shade);
    } else {
      drawLeaf(painter, leaf, { shade, size: sizeOf(effect.fleck, i) });
    }
  }
}
