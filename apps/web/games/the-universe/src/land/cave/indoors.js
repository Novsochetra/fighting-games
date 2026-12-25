import { clamp, lerp } from '../../sim/core.js';
import { along, apart, dot, minus, scale, size, unit } from '../vectors.js';
import { lightAt } from './light-at.js';
import { rayThrough } from './rays.js';

const OUTDOORS = Object.freeze({ sky: 1, sun: 1, glow: [0, 0, 0] });

function sunBy(opening, place, sun) {
  const { at, out, wide } = opening;
  const { way, power } = rayThrough(opening, sun);
  const far = dot(minus(at, place), out);
  if (far < 0) {
    return power;
  }

  const spot = power ? along(place, way, far / dot(way, out)) : place;

  return power * clamp((1.02 - apart(spot, at) / wide) / 0.16);
}

export function lightOn(caves, at, sun) {
  const cave = caves.isInside(at) ? caves.caveAt(at) : null;
  if (!cave) {
    return OUTDOORS;
  }

  const light = lightAt(cave.lit, cave.grid.from(at));
  const { openings } = cave.plan;

  return {
    sky: clamp(light[0] * 1.3),
    sun: Math.max(0, ...openings.map((hole, i) => light[4 + i] * sunBy(hole, at, sun))),
    glow: [light[1], light[2], light[3]],
  };
}

export const easeLight = (from, to, share) => ({
  sky: lerp(from.sky, to.sky, share),
  sun: lerp(from.sun, to.sun, share),
  glow: from.glow.map((part, i) => lerp(part, to.glow[i], share)),
});

export const waistOf = (eyes) => scale(unit(eyes), size(eyes) - 0.85);

export const shadeOf = ({ sky, sun }) => 1 - Math.max(sky, sun);

const paler = (glow) => {
  const pale = (glow[0] + glow[1] + glow[2]) / 3;

  return glow.map((part) => lerp(pale, part, 0.55));
};

export const bodyLight = ({ sky, sun, glow }) => ({
  sun,
  sky: 0.12 + 0.88 * sky,
  inner: paler(glow).map((part) => part * 1.1 + 0.05 * (1 - sky)),
});
