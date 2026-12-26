import { shadeColor } from '../../../lib/color.js';
import { CYCLE_WIDTH, TAU, isOnScreen, scrollX, trait } from './motion.js';
import { drawPaintedAnimal } from './painted-animal.js';

const SALT = 21000;
const WIDTH = 5;
// [x, y, width, height] wing rects and the dark body, wings spread and wings raised; `lift` is how far
// the beat takes it up
const POSES = [
  {
    lift: 0,
    wings: [
      [0, 0, 2, 2],
      [3, 0, 2, 2],
      [1, 2, 1, 1],
      [3, 2, 1, 1],
    ],
    body: [2, 1, 1, 1],
  },
  {
    lift: 1,
    wings: [
      [1, 0, 1, 2],
      [3, 0, 1, 2],
    ],
    body: [2, 1, 1, 2],
  },
];

// two slow swings and a long sideways wander make a lazy looping path, and now and then it glides
// with its wings spread (beat 0)
function butterflyAt(i, { effect, tick, cameraX }) {
  const seed = i + SALT;
  const swing = (slot, rate, reach) =>
    Math.sin(tick * rate * (0.6 + trait(seed, slot) * 0.8) + trait(seed, slot + 1) * TAU) * reach;
  const wander = (trait(seed, 9) - 0.5) * 0.12 * tick;
  const baseX = trait(seed, 0) * CYCLE_WIDTH + wander + swing(1, 0.013, 22) + swing(3, 0.031, 6);
  const middle = (effect.top + effect.bottom) / 2;
  const reachY = (effect.bottom - effect.top) / 2 - 3;
  const gliding = Math.sin(tick * 0.017 + trait(seed, 5) * TAU) > 0.75;
  const beat = Math.floor((tick + seed) / (4 + (i % 3)));

  return {
    x: Math.round(scrollX(baseX, { cameraX, drift: effect.drift })),
    y: Math.round(middle + swing(6, 0.019, reachY * 0.7) + swing(11, 0.047, reachY * 0.3)),
    beat: gliding ? 0 : beat,
  };
}

function drawButterfly(painter, { x, y, beat }, wing) {
  const pose = POSES[beat % POSES.length];
  const parts = [
    [wing, pose.wings],
    [shadeColor(wing, -0.6), [pose.body]],
  ];
  for (const [color, rects] of parts) {
    painter.use(color);
    for (const [offsetX, offsetY, width, height] of rects) {
      painter.rect(x + offsetX, y - pose.lift + offsetY, width, height);
    }
  }
}

// `frames`: the beats of each kind of them, cut from a painting, wings spread first
export function drawButterflies(painter, { effect, tick, cameraX, colors, sprites }) {
  const wings = colors.butterflies;
  for (let i = 0; i < effect.count; i++) {
    const butterfly = butterflyAt(i, { effect, tick, cameraX });
    if (!isOnScreen(butterfly.x, butterfly.y, WIDTH)) {
      continue;
    }

    if (effect.frames) {
      const beats = effect.frames[i % effect.frames.length];
      drawPaintedAnimal(painter, sprites, beats[butterfly.beat % beats.length], butterfly);
    } else {
      drawButterfly(painter, butterfly, wings[i % wings.length]);
    }
  }
}
