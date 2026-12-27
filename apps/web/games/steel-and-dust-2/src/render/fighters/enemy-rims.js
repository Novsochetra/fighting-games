import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { PIXEL } from '../fx/fine-pixels.js';
import { drawEnemyFrame } from './enemy-sprites.js';
import { hitTint } from './hit-wash.js';
import { isTelegraphing } from './windup.js';

const RIM = [
  [-1, 0],
  [1, 0],
  [0, -1],
];

// a zone's tint may outline its raiders (`rim`, a colour): the sprite's shape in it a pixel out on
// each side and over the head, under the sprite, so its silhouette holds against the rock behind
export function drawRim(painter, sheets, { at, rim }) {
  if (!rim) {
    return;
  }

  for (const [dx, dy] of RIM) {
    drawEnemyFrame(painter, sheets, { ...at, x: at.x + dx, y: at.y + dy, tint: rim });
  }
}

export function drawSunRim(painter, sheets, { at, rimLight }) {
  if (!rimLight) {
    return;
  }

  const { color: tint, side } = rimLight;
  drawEnemyFrame(painter, sheets, { ...at, x: at.x + side * PIXEL, tint });
  drawEnemyFrame(painter, sheets, { ...at, y: at.y - PIXEL, tint });
}

// red or gold washed over a giant's teal skin turns all of him a dead brown or olive, so his wind-up
// and a blow his armour takes show as an edge of that colour, his own left as they are
export function rimOf(fighter, { zoneTint, tickCount }) {
  const { wades, flash } = fighter.def;
  if ((wades || flash?.lit) && isTelegraphing(fighter, tickCount)) {
    return wades ? FX_COLORS.telegraph : FX_COLORS.tellRim;
  }

  const isArmoured = wades && hitTint(fighter, tickCount) === COLORS.gold;

  return isArmoured ? COLORS.gold : (zoneTint?.rim ?? null);
}
