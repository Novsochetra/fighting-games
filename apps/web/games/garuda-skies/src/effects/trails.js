import { RIBBON_LIMIT } from '../engine/limits.js';
import { add, lengthOf, scale, subtract } from '../lib/vectors.js';
import { offsetBetween } from '../lib/wrapped.js';

const NEAR = { gap: 5, points: 90 };
const FAR = { gap: 13, points: 24 };
const ROUND_LENGTH = 26;

function extend(trail, spot, strength, { gap, points }) {
  const last = trail[trail.length - 1];
  const step = last ? lengthOf(subtract(spot, last.spot)) : Infinity;

  if (step > 400) {
    trail.length = 0;
  }

  if (step > gap) {
    trail.push({ spot, strength });
    if (trail.length > points) {
      trail.shift();
    }
  }
}

function createLines() {
  const numbers = new Float32Array(RIBBON_LIMIT * 4);
  const lines = { numbers, count: 0 };

  lines.push = (from, upto, fade) => {
    if (lines.count + 2 <= RIBBON_LIMIT) {
      numbers.set([...from, fade, ...upto, fade], lines.count * 4);
      lines.count += 2;
    }
  };

  return lines;
}

function drawTrail(lines, { points, tip }, eye) {
  for (let i = 0; i < points.length; i++) {
    const next = points[i + 1]?.spot ?? tip;
    const fade = Math.min(1, (i / points.length) * 1.6) * points[i].strength;
    if (fade > 0.05) {
      lines.push(offsetBetween(eye, points[i].spot), offsetBetween(eye, next), fade);
    }
  }
}

function drawRounds(lines, tracers, eye) {
  for (const { spot, dir } of tracers) {
    const offset = offsetBetween(eye, spot);
    lines.push(offset, add(offset, scale(dir, ROUND_LENGTH)), 2);
  }
}

export function createTrails() {
  const trails = new Map();
  const lines = createLines();

  return {
    extend: (id, tips, { strength, isNear }) => {
      const pair = trails.get(id) ?? tips.map(() => ({ points: [], tip: null }));
      trails.set(id, pair);

      pair.forEach((trail, side) => {
        trail.tip = tips[side];
        extend(trail.points, tips[side], strength, isNear ? NEAR : FAR);
      });
    },

    drop: (id) => trails.delete(id),

    write: (eye, tracers) => {
      lines.count = 0;
      for (const pair of trails.values()) {
        pair.forEach((trail) => drawTrail(lines, trail, eye));
      }

      drawRounds(lines, tracers, eye);

      return lines;
    },
  };
}
