import { TAU, clamp } from '../lib/scalar.js';
import { seededRandom } from '../lib/random.js';

const shuffled = new Uint8Array(1024);
const gradientX = new Float32Array(256);
const gradientY = new Float32Array(256);

// Rounded, as browsers differ in the last digits of a sine: players online must share one land.
const steady = (value) => Math.round(value * 1e5) / 1e5;

function fillTables() {
  const random = seededRandom(7331);
  const order = Array.from({ length: 256 }, (_, i) => i);

  for (let i = 255; i > 0; i--) {
    const j = Math.floor(random() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }

  for (let i = 0; i < 1024; i++) {
    shuffled[i] = order[i & 255];
  }

  for (let i = 0; i < 256; i++) {
    gradientX[i] = steady(Math.cos((i / 256) * TAU) * 1.5);
    gradientY[i] = steady(Math.sin((i / 256) * TAU) * 1.5);
  }
}

fillTables();

const ease = (along) => along * along * along * (along * (along * 6 - 15) + 10);

function cornerOf(cell, period) {
  const low = (cell % period) | 0;

  return low < 0 ? low + period : low;
}

// Gradient noise whose lattice wraps every `period` cells: this is what makes the land tile.
export function noise(x, y, period, salt) {
  const floorX = Math.floor(x) | 0;
  const floorY = Math.floor(y) | 0;
  const leftX = cornerOf(floorX, period);
  const lowY = cornerOf(floorY, period);
  const highY = lowY + 1 === period ? 0 : lowY + 1;

  const leftRow = shuffled[(leftX + salt) & 255];
  const rightRow = shuffled[((leftX + 1 === period ? 0 : leftX + 1) + salt) & 255];
  const corner00 = shuffled[leftRow + (lowY & 255)];
  const corner10 = shuffled[rightRow + (lowY & 255)];
  const corner01 = shuffled[leftRow + (highY & 255)];
  const corner11 = shuffled[rightRow + (highY & 255)];

  const alongX = x - floorX;
  const alongY = y - floorY;
  const value00 = gradientX[corner00] * alongX + gradientY[corner00] * alongY;
  const value10 = gradientX[corner10] * (alongX - 1) + gradientY[corner10] * alongY;
  const value01 = gradientX[corner01] * alongX + gradientY[corner01] * (alongY - 1);
  const value11 = gradientX[corner11] * (alongX - 1) + gradientY[corner11] * (alongY - 1);
  const low = value00 + (value10 - value00) * ease(alongX);
  const high = value01 + (value11 - value01) * ease(alongX);

  return low + (high - low) * ease(alongY);
}

export function fractal(x, y, { period, octaves, salt, gain = 0.5 }) {
  let total = 0;
  let weight = 1;
  let reach = 0;
  let cycles = period;

  for (let i = 0; i < octaves; i++) {
    total += noise(x * cycles, y * cycles, cycles, salt + i * 37) * weight;
    reach += weight;
    weight *= gain;
    cycles *= 2;
  }

  return total / reach;
}

export function ridges(x, y, { period, octaves, salt }) {
  let total = 0;
  let weight = 1;
  let reach = 0;
  let cycles = period;
  let carry = 1;

  for (let i = 0; i < octaves; i++) {
    const crest = 1 - Math.abs(noise(x * cycles, y * cycles, cycles, salt + i * 53)) * 1.7;
    const sharp = crest > 0 ? crest * crest : 0;
    total += sharp * weight * carry;
    reach += weight;
    carry = clamp(sharp * 1.6, 0, 1);
    weight *= 0.5;
    cycles *= 2;
  }

  return total / reach;
}
