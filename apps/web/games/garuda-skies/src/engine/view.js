import { TILE } from '../config.js';
import { lightOf, sunOf } from '../data/worlds.js';
import { wrap } from '../lib/scalar.js';
import { MARK_LIMIT, SHADOW_LIMIT, WAKE_LIMIT } from './limits.js';

export function createView(worldId) {
  const light = lightOf(worldId);

  return {
    sun: sunOf(worldId),
    shadowSun: [light.x, light.y, light.z],
    time: 0,
    drift: [0, 0],
    mist: 0,
    reflect: true,
    reveal: 2,
    plain: false,
    edge: new Float32Array(4),
    flash: new Float32Array(4),
    shadows: {
      count: 0,
      spots: new Float32Array(SHADOW_LIMIT * 4),
      axes: new Float32Array(SHADOW_LIMIT * 4),
    },
    marks: {
      count: 0,
      spots: new Float32Array(MARK_LIMIT * 4),
      kinds: new Float32Array(MARK_LIMIT),
    },
    wake: { count: 0, spots: new Float32Array(WAKE_LIMIT * 4) },
    models: [],
    plumes: [],
    puffs: { count: 0, numbers: new Float32Array(0) },
    ribbons: { count: 0, numbers: new Float32Array(0) },
    motes: { crowd: 0, flow: [0, 0, 0] },
  };
}

export const eyeInTile = ([x, y, deep]) => [wrap(x, TILE), y, wrap(deep, TILE)];

export function lensOf({ tall, shift }, { width, height }) {
  return [(tall * width) / height, tall, shift];
}
