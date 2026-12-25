import { smooth } from '../sim/core.js';
import { swimTilt } from './swim.js';

const NIGHT_POWER = 1.1;
const DEEP_POWER = 4.2;
const CAVE_POWER = 1.1;
const LIGHT_REACH = 20;
const DIMMEST = 0.12;

export const lightAtDepth = (depth) =>
  Math.max(DIMMEST, Math.exp(-Math.max(0, depth) / LIGHT_REACH));

const WALKING_TILT = -0.16;

export function torchTilt({ pitch, swim, isFirst }) {
  if (isFirst) {
    return pitch;
  }

  return swim ? swimTilt(pitch, true) : WALKING_TILT;
}

export function lampPower({ isOn, sunUp, depth, shade = 0 }) {
  if (!isOn) {
    return 0;
  }

  const night = smooth(0.06, -0.12, sunUp) * NIGHT_POWER;
  const deep = smooth(0, 3, depth) * DEEP_POWER;
  const dark = smooth(0.4, 0.85, shade) * CAVE_POWER;

  return Math.max(night, deep, dark);
}
