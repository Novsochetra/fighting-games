import { mix, smooth } from '../../../lib/scalar.js';
import { gapTo } from './places.js';
import { FALLS } from './plan.js';

export const LEAPS = [
  { back: 0, foot: 0, top: 112 },
  { back: 90, foot: 112, top: 196 },
];
const POOL = -6;
const PLAIN = 9;
const HALF = 200;
const FRONT = -190;
const BACK = 290;

export function fallNear(x, deep) {
  for (const fall of FALLS) {
    const left = gapTo(x, fall.x);
    const back = gapTo(deep, fall.z);
    if (Math.abs(left) < HALF && back > FRONT && back < BACK) {
      return { left, back };
    }
  }

  return null;
}

const isPool = (left, back) => {
  const acrossX = left / 84;
  const acrossZ = (back + 34) / 52;

  return back < 0 && acrossX * acrossX + acrossZ * acrossZ < 1;
};

const isStream = (left, back) => back >= 0 && back < 186 && Math.abs(left) < 34;

export const isWetRock = ({ left, back }) => isStream(left, back);

export function shapeFall({ left, back }, natural) {
  if (isPool(left, back)) {
    return POOL;
  }

  const side = 1 - smooth(96, HALF, Math.abs(left));
  if (back < 0) {
    return mix(natural, PLAIN, side * smooth(FRONT, -90, back));
  }

  const { top } = LEAPS[back < LEAPS[1].back ? 0 : 1];
  const shelf = isStream(left, back) ? top : top + 7;

  return mix(
    natural,
    Math.max(shelf, back > 190 ? natural : 0),
    side * (1 - smooth(200, BACK, back)),
  );
}
