import { KING_COLORS } from '../../art/king-colors.js';
import { BOMBS_AT, PRESSURE, STEAM_AT } from '../../data/enemies/pressure-king-beats.js';
import { burnt, hasBurst } from '../../sim/hazards/pressure-king-bombs.js';
import { flicker } from './fine-pixels.js';
import { fillBar } from './whole-pixels.js';

const { heart, glow, light, ember, coal, shade, steam } = KING_COLORS;

const isBright = (share, tick) => share < 0.7 || (tick >> 1) % 2 === 0;

// a stretch of the floor something comes down on: as long as it strikes, and light runs in on its middle from both ends
// as the blow comes nearer
export function drawFloorMark({ context }, { x, floor, half, share, tick }) {
  const runs = half * share;
  context.fillStyle = shade;
  context.globalAlpha = 0.5;
  fillBar(context, { x: x - half, y: floor - 1, width: half * 2, height: 5 });
  context.fillStyle = light;
  context.globalAlpha = 0.35 + 0.35 * share;
  fillBar(context, { x: x - half, y: floor, width: runs, height: 3 });
  fillBar(context, { x: x + half - runs, y: floor, width: runs, height: 3 });
  context.globalAlpha = 1;
  context.fillStyle = isBright(share, tick) ? glow : ember;
  fillBar(context, { x: x - half, y: floor + 1, width: half * 2 });
  for (const side of [-1, 1]) {
    fillBar(context, { x: x + side * half - 1, y: floor - 5, width: 2, height: 8 });
  }
}

export function drawBombMark(painter, bomb) {
  if (!hasBurst(bomb)) {
    const { x, floor } = bomb.to;
    const { half } = BOMBS_AT;
    drawFloorMark(painter, { x, floor, half, share: burnt(bomb), tick: bomb.time });
  }
}

// how soon a joint blows, in the steps it is lit by: far off, next but one, next, and now
const SOONS = [70, 34, 14];
const LIT = [
  { color: coal, alpha: 0.55, tall: 1 },
  { color: ember, alpha: 0.8, tall: 1 },
  { color: light, alpha: 1, tall: 2 },
  { color: glow, alpha: 1, tall: 3 },
];
const SLOT = 7;

// a row of hot slots in the floor; once it has let go it is black and cold
export function drawJointMark({ context }, { x, floor, time, blowsIn }) {
  const { half } = STEAM_AT;
  const isDone = time >= blowsIn + PRESSURE.blows;
  context.fillStyle = shade;
  context.globalAlpha = 0.6;
  fillBar(context, { x: x - half, y: floor - 1, width: half * 2, height: 4 });
  context.globalAlpha = 1;
  if (isDone) {
    return;
  }

  const level = SOONS.filter((soon) => blowsIn - time <= soon).length;
  const { color, alpha, tall } = LIT[level];
  context.fillStyle = color;
  context.globalAlpha = level === 2 && (time >> 2) % 2 ? 0.55 : alpha;
  for (let at = -half + 1; at < half; at += SLOT) {
    fillBar(context, { x: x + at, y: floor + 1 - tall / 2, width: SLOT - 2, height: tall });
  }

  context.globalAlpha = 1;
  if (level > 0) {
    drawWisps(context, { x, floor, time, level });
  }
}

// the first of the steam through the slots, higher the nearer it is
function drawWisps(context, { x, floor, time, level }) {
  const { half } = STEAM_AT;
  context.fillStyle = level === 3 ? heart : steam[1];
  for (let i = 0; i < level * 4; i++) {
    const age = (time + i * 5) % 16;
    const aside = (flicker(i, (time + i * 5) >> 4) - 0.5) * 2 * (half - 3);
    context.globalAlpha = 0.8 - age * 0.04;
    fillBar(context, {
      ...{ x: x + aside, y: floor - 2 - age * (0.6 + level * 0.5) },
      ...{ width: level > 1 ? 2 : 1, height: 2 + level },
    });
  }

  context.globalAlpha = 1;
}
