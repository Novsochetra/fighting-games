import { VIEW_WIDTH } from '../../config.js';
import { hashInt } from '../../lib/math.js';
import { footingAt } from '../stage/terrain.js';

const STEP = 4;
const DEPTH = 4;

// the crack zigzags a few px down the face of the ground, never over its surface; its points are
// fixed to the road, so the same stretch of road always cracks the same way
export function fissurePoints(terrain, { left, right }) {
  const points = [];
  for (let x = Math.floor(left / STEP) * STEP; x <= right + STEP; x += STEP) {
    points.push([x, footingAt(terrain, x) + 1 + (hashInt(x / STEP) % DEPTH)]);
  }

  return points;
}

// how far each way the crack has run, at a steady pace, as the hero has to jump it as it passes
// (rifts.js runs with it)
export function fissureReach({ time, run }) {
  return Math.min(1, time / run) * VIEW_WIDTH;
}

// a crack that runs out from `x` both ways across the screen over `run` ticks
export function addFissure(game, { x, color, run, duration }) {
  const left = game.camera.x - STEP;
  const points = fissurePoints(game.terrain, { left, right: left + VIEW_WIDTH + STEP });
  game.effects.push({ kind: 'fissure', x, points, color, run, time: 0, duration });
}
