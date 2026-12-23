import { AP_COLORS } from '../../art/ap-colors.js';
import { clamp, smoothstep } from '../../lib/math.js';
import { drawGlow } from '../scene/lure-stamps.js';
import { layBanks, thickness } from './ap-mist.js';

const SHEET = { width: 132, height: 56, floor: 48 };
// bank over bank it climbs to the ends of her hair, each thinner than the one under it
const HIGHER = [
  { up: 4, alpha: 1, slid: 700 },
  { up: 13, alpha: 0.8, slid: 1600 },
  { up: 22, alpha: 0.55, slid: 2500 },
];
const ROUND = { width: 128, height: 92, power: 0.6, alpha: 1, blend: 'destination-in' };
const LIT = { width: 110, height: 84, power: 0.8, alpha: 0.7, blend: 'source-atop' };
// it comes along a little behind her, and lies lower the higher she is: all of it to `low` over the
// road, none from `high`
const DRAGS = 9;
const RAMP = [AP_COLORS.mote];
const HEIGHT = { low: 50, high: 120 };
// while she throws her hair, from so long before a blow to so long after it, only so much of it is left
const PARTS = { before: 8, after: 14, eases: 6, left: 0.25 };
// and none of it ever lies over her face
const FACE = { width: 34, height: 40, power: 0.5, alpha: 1, blend: 'destination-out', ahead: 4 };
// put together on a canvas of its own, one a view
const sheets = new WeakMap();

const nearness = (up) => clamp((HEIGHT.high - up) / (HEIGHT.high - HEIGHT.low), 0, 1);

// 0 to 1, how far it has parted for a blow at tick `at` of her move
function parted(time, at) {
  const { before, after, eases } = PARTS;
  const since = Math.min(time - at + before + eases, at + after + eases - time);

  return smoothstep(since / eases);
}

export function mistLeft({ move, moveTime }) {
  const most = Math.max(0, ...(move?.lashes ?? []).map((at) => parted(moveTime, at)));

  return 1 - (1 - PARTS.left) * most;
}

function layClimbing(painter, { time }, fx) {
  const { width, height, floor } = SHEET;
  const canvas = sheets.get(painter.stamps) ?? painter.stamps.createCanvas(width, height);
  sheets.set(painter.stamps, canvas);
  canvas.width = width;
  const context = canvas.getContext('2d');
  for (const { up, alpha, slid } of HIGHER) {
    context.globalAlpha = alpha;
    layBanks(context, { time: time + slid, left: 0, right: width, floor: floor - up }, fx);
  }

  context.globalAlpha = 1;
  const middle = { ramp: RAMP, x: width / 2, y: floor - 6 };
  drawGlow({ ...painter, context }, { ...LIT, ...middle, name: 'ap-mist-shone' });
  drawGlow({ ...painter, context }, { ...ROUND, ...middle, name: 'ap-mist-round' });

  return canvas;
}

// the mist that has climbed up round her, over the ends of her hair: she drags it along
export function drawMistRound(painter, mist, { fx }) {
  const { owner, y } = mist;
  const near = owner ? nearness(y - owner.y) * thickness(mist) * mistLeft(owner) : 0;
  if (!painter.stamps || near <= 0) {
    return;
  }

  const canvas = layClimbing(painter, mist, fx);
  const left = Math.round(owner.x - owner.vx * DRAGS - SHEET.width / 2);
  const face = { x: owner.x + owner.facing * FACE.ahead - left, y: SHEET.floor - (y - owner.y) };
  const context = canvas.getContext('2d');
  drawGlow({ ...painter, context }, { ...FACE, ...face, ramp: RAMP, name: 'ap-mist-off-her' });
  painter.context.globalAlpha = near;
  painter.context.drawImage(canvas, left, Math.round(y) - SHEET.floor);
  painter.context.globalAlpha = 1;
}
