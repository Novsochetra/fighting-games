import { KING_COLORS } from '../../art/king-colors.js';
import { BOMBS_AT, PRESSURE, STEAM_AT } from '../../data/enemies/pressure-king-beats.js';
import { shareOver } from '../../lib/math.js';
import { BURSTS_FOR, burnt } from '../../sim/hazards/pressure-king-bombs.js';
import { flicker } from './fine-pixels.js';
import { drawHeat } from './pressure-king-heat.js';
import { fillBar } from './whole-pixels.js';

const { heart, steam } = KING_COLORS;

export function drawFloorMark(painter, sheets, { x, half, ...sign }) {
  drawHeat(painter, sheets, { ...sign, from: x - half, to: x + half, start: x });
}

export function drawBombMark(painter, bomb, sheets) {
  const { time, lasts, fuse, dock, to } = bomb;
  const { half } = BOMBS_AT;
  const cools = shareOver([0, BURSTS_FOR], time - lasts - fuse);
  drawFloorMark(painter, sheets, { ...to, dock, half, share: burnt(bomb), cools, time });
}

// how soon a joint blows, in the steps its steam grows by: far off, next but one, next, and now
const SOONS = [70, 34, 14];
// the least a joint is cracked while others still come before it
const FAR_OFF = 0.16;

const jointHeat = ({ time, blowsIn }) => Math.max(FAR_OFF, 1 - (blowsIn - time) / SOONS[0]);

export function drawJointMark(painter, joint, sheets) {
  const { x, floor, time, blowsIn, dock } = joint;
  const cools = shareOver([0, PRESSURE.fades], time - blowsIn - PRESSURE.blows);
  const share = Math.min(1, jointHeat(joint));
  drawFloorMark(painter, sheets, { x, half: STEAM_AT.half, floor, dock, share, cools, time });

  const level = SOONS.filter((soon) => blowsIn - time <= soon).length;
  if (level > 0 && time < blowsIn + PRESSURE.blows) {
    drawWisps(painter, { x, floor, time, level });
  }
}

function drawWisps({ context }, { x, floor, time, level }) {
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
