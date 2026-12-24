import { GRAPHITE, NAVY } from '../../art/model-colors.js';
import { board, box, plate } from '../sculpt/plates.js';
import { around } from '../sculpt/seams.js';
import { band, strapProfile, wrap } from '../sculpt/shapes.js';
import { limbSkin } from '../sculpt/skins.js';

const WRIST = 0.35;
const TURNED_IN = 0.55;

const FINGERS = [
  { depth: 0.046, length: 0.072 },
  { depth: 0.016, length: 0.082 },
  { depth: -0.014, length: 0.077 },
  { depth: -0.042, length: 0.064 },
];

const THUMB = [
  [-0.014, 0.835, 0.04],
  [-0.03, 0.8, 0.074],
  [-0.036, 0.766, 0.08],
  [-0.037, 0.754, 0.08],
];

const PALM = [
  { y: 0.9, wide: 0.05, front: 0.052, square: 2.6 },
  { y: 0.865, wide: 0.047, front: 0.05, square: 2.6 },
  { y: 0.835, wide: 0.05, front: 0.063, square: 2.6 },
  { y: 0.79, wide: 0.05, front: 0.072, square: 2.6 },
  { y: 0.765, wide: 0.042, front: 0.066, square: 2.6 },
  { y: 0.755, wide: 0.012, front: 0.03, square: 2.6 },
];

// A hand is drawn about its own wrist, with its back to its side, then turned so the back shows.
function handOf(side) {
  const [ahead, across] = [Math.cos(TURNED_IN), Math.sin(TURNED_IN)];
  const turned = ([x, y, depth]) => [
    side * (x * ahead - depth * across),
    y,
    x * across + depth * ahead,
  ];
  const place = ([x, y, depth]) => {
    const [out, height, front] = turned([x, y, depth]);

    return [out + side * WRIST, height, front];
  };
  const palm = limbSkin(PALM);

  return {
    turned,
    place,
    palm: {
      at: (turn, height) => place(palm.at(turn, height)),
      core: (turn, height) => place(palm.core(turn, height)),
    },
  };
}

function sculptPalm(clay, { palm, place, turned }) {
  wrap(clay, palm, { from: 0.9, to: 0.756, steps: 9, sides: 16 });
  clay.paint('paint', GRAPHITE);
  band(clay, around(palm, 0.868, 16), strapProfile(0.026, 0.01), { isClosed: true });
  const knuckles = board({ at: place([0.043, 0.805, 0.002]), facing: turned([1, 0.1, 0]) });
  plate(clay, knuckles, box(0.082, 0.036, 0.01), { depth: 0.013, bevel: 0.006 });
}

export function sculptGlove(clay, side) {
  const hand = handOf(side);

  clay.paint('paint', NAVY);
  sculptPalm(clay, hand);
  clay.paint('paint', NAVY);

  for (const { depth, length } of FINGERS) {
    const end = 0.772 - length;
    const finger = [
      [0.008, 0.785, depth],
      [0.012, 0.772 - length * 0.5, depth + 0.003],
      [-0.006, end + 0.008, depth + 0.006],
      [-0.013, end, depth + 0.006],
    ];
    clay.tube(finger.map(hand.place), [0.0185, 0.019, 0.017, 0.007]);
  }

  clay.tube(THUMB.map(hand.place), [0.024, 0.023, 0.02, 0.008]);
}
