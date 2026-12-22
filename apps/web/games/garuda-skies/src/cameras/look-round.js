import { axesFrom, place } from '../lib/axes.js';
import { DEGREE, clamp } from '../lib/scalar.js';

const FARTHEST_TURN = 170 * DEGREE;
const FARTHEST_TILT = 120 * DEGREE;
const PAN_METRES = 300;
const PAN_CLIMB = 240;

export const NO_LOOK = { x: 0, y: 0 };

export const turnOf = ({ x }) => x * FARTHEST_TURN;

export const tiltOf = ({ y }, [lowest, highest]) => clamp(-y * FARTHEST_TILT, lowest, highest);

// Turned by the pilot's own neck, so `axes` is what the head was looking along before.
export function turnHead(axes, look, tilts) {
  return axesFrom(turnOf(look), tiltOf(look, tilts), 0).map((way) => place(axes, way));
}

// The land follows the finger as a map does, and the view climbs, so the jet stays in it longer.
export const panOf = ({ x, y }) => [
  -x * PAN_METRES,
  Math.min(1, Math.hypot(x, y)) * PAN_CLIMB,
  y * PAN_METRES,
];
