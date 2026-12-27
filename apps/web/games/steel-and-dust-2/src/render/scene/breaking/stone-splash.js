import { trait } from '../ambient/motion.js';

// the first so many looks of a chunk are the great stones
const GREAT = 5;
// the water moves on so many ticks at a time, as the road's other splashes do
const HOLDS = 3;
const CROWN = { lasts: 15, high: 12, half: 4 };
// its foot is strokes of several lengths and its edge is lit only here and there, or it would stand on the water like a box
const TORN = { rows: 5, lit: 0.45 };
const DROPS = 9;
const LIT_DROP = 5;
const FLIGHT = 30;
const WEIGHT = 0.13;
// two rings run out one after the other, a few rows deep as they are seen from the side
const RINGS = [
  { late: 4, lasts: 40, row: 1 },
  { late: 15, lasts: 34, row: 2 },
];
const DASH = 4;

const tornFoot = (out, up) => Math.min(up - 1, Math.floor(trait(out >> 1, 9) * TORN.rows));

function drawCrown(context, { x, y, age, strength, colors }) {
  const { crest, cup } = colors;
  const share = age / CROWN.lasts;
  const half = Math.round((CROWN.half + 5 * share) * strength);
  const high = CROWN.high * strength * Math.sin(Math.PI * (0.15 + 0.85 * share));

  for (let out = -half; out <= half; out++) {
    const rim = Math.abs(out) / half;
    const up = Math.round(high * (rim ** 2 * (0.6 + 0.5 * trait(out, 4)) + 0.2));
    const from = share > 0.6 ? Math.round(up * (share - 0.4)) : tornFoot(out, up);
    for (let row = from; row < up; row++) {
      context.fillStyle = row === up - 1 && trait(out, 11) > TORN.lit ? crest : cup;
      context.fillRect(x + out + (row * 2 > high ? Math.sign(out) : 0), y - 1 - row, 1, 1);
    }
  }
}

function drawDrops(context, { x, y, age, look, strength, colors }) {
  const { foam, crest, cup } = colors;

  for (let i = 0; i < DROPS; i++) {
    const vx = (i - (DROPS - 1) / 2) * 0.24 * strength + (trait(i, look) - 0.5) * 0.3;
    const vy = (1.3 + trait(i + look * 9, 2) * 1.3) * strength;
    const up = vy * age - (WEIGHT * age * age) / 2;
    if (up > 1) {
      const rises = vy > WEIGHT * age * 1.6;
      const light = i % 3 ? crest : cup;
      context.fillStyle = i === LIT_DROP ? foam : light;
      context.fillRect(Math.round(x + vx * age), Math.round(y - up), 1, rises && i % 2 ? 2 : 1);
    }
  }
}

function dashColor({ crest, pale, ring }, share, rim) {
  if (share > 0.7 || rim > 0.86) {
    return ring;
  }

  return share < 0.35 && rim < 0.6 ? crest : pale;
}

function drawRing(context, { x, y, age, look, colors }, { late, lasts, row }) {
  const share = (age - late) / lasts;
  if (share <= 0 || share >= 1) {
    return;
  }

  const reach = Math.round(4 + 22 * share ** 0.75);
  for (let out = -reach; out < reach; out++) {
    const rim = Math.abs(out + 0.5) / reach;
    const stroke = trait(Math.floor((out + 60) / DASH), look + row * 7);
    if (stroke < 0.24 + 0.5 * share + (rim > 0.86 ? 0.2 : 0)) {
      continue;
    }

    const bow = Math.round((1 + share) * Math.sqrt(1 - rim * rim));
    const down = stroke > 0.62 ? row + bow : Math.max(0, row - bow);
    context.fillStyle = dashColor(colors, share, rim);
    context.fillRect(x + out, y + down, 1, 1);
  }
}

// `colors` are the water's own: `WADE_COLORS`, or a zone's `wade`
export function drawSplash(context, { x, y, age, look, colors }) {
  if (age < 0) {
    return;
  }

  const held = Math.floor(age / HOLDS) * HOLDS;
  const strength = look < GREAT ? 1 : 0.6;
  const splash = { x, y, age: held, look, strength, colors };
  for (const one of RINGS) {
    drawRing(context, splash, one);
  }

  if (age < CROWN.lasts) {
    drawCrown(context, splash);
  }

  if (age < FLIGHT) {
    drawDrops(context, splash);
  }
}
