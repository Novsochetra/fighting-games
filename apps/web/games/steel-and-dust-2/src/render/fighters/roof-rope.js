import { HANGER_ROPE } from '../../art/hanger-colors.js';
import { HANGER } from '../../data/roof-hanger.js';
import { PIXEL, snap } from '../fx/fine-pixels.js';
import { drawEnemyFrame } from './enemy-sprites.js';
import { enemySheetReady } from './enemy-sheets.js';
import { drawGrit, drawLetGo } from './rope-after.js';

const SCREEN_TOP = -8;
const TWIST = 4 * PIXEL;
const HANG_TICKS = 14;

export function drawBraid(painter, x, from, to) {
  const left = snap(x) - 2 * PIXEL;
  const top = Math.max(SCREEN_TOP, snap(from));
  const height = snap(to) - top;
  if (height <= 0) {
    return;
  }

  painter.use(HANGER_ROPE.edge).rect(left, top, 4 * PIXEL, height);
  painter.use(HANGER_ROPE.strand).rect(left + PIXEL, top, 2 * PIXEL, height);
  painter.use(HANGER_ROPE.twist);
  for (let y = top; y < top + height - PIXEL; y += TWIST) {
    painter.rect(left + PIXEL, y, PIXEL, PIXEL).rect(left + 2 * PIXEL, y + PIXEL, PIXEL, PIXEL);
  }
}

const onRope = (fighter) =>
  fighter.dropping || (fighter.state === 'attack' && Boolean(fighter.move?.rope));

// the upside-down strip shows him by his ankles, which want no rope behind his back
const byAnkles = (fighter) => fighter.move?.id === 'hangerRopeBack' && fighter.state === 'attack';

const justLanded = (fighter) => fighter.state === 'attack' && Boolean(fighter.move?.lands);

export function drawRoofRope(painter, fighter) {
  if (fighter.ropeTop === null || fighter.ropeTop === undefined) {
    return;
  }

  if (justLanded(fighter)) {
    drawLetGo(painter, fighter, drawBraid);
    return;
  }

  if (!onRope(fighter)) {
    return;
  }

  // the rope's tail hangs on past him while his hands are on it
  const end = byAnkles(fighter) ? fighter.ropeTop + 6 : fighter.y - 2;

  drawBraid(painter, fighter.x, fighter.ropeTop, end);
  if (!byAnkles(fighter)) {
    drawGrit(painter, fighter);
  }
}

// waiting his turn under the roof, head down on his rope, before he is anyone to strike
export function drawHangingMark(painter, mark, { enemySheets, heroX }) {
  if (!enemySheetReady(enemySheets, 'hanger')) {
    return;
  }

  drawBraid(painter, mark.x, mark.roofY, mark.roofY + 6);
  drawEnemyFrame(painter, enemySheets, {
    id: 'hanger',
    frame: ['hang', Math.floor(mark.time / HANG_TICKS) % 2],
    x: mark.x,
    y: mark.roofY + HANGER.hangsDrawn,
    facing: heroX >= mark.x ? 1 : -1,
  });
}
