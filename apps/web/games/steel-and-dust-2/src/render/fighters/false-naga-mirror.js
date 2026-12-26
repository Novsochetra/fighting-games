import { surfaceAt } from '../../data/missions/floods.js';
import { isInOpenPool, rowAt } from '../../sim/bosses/false-naga-places.js';
import { drawEnemyFrame } from './enemy-sprites.js';
import { drawInLake, stonesOf } from './false-naga-lake.js';
import { frameOf, raisedBy } from './false-naga-pose.js';
import { clipped } from './false-naga-waters.js';

// the pool that has lifted it off its bed shows it again, turned over, so many rows deep
const DEEP = 26;
const SIDES = 90;
const CLEAR = 0.5;
// lifted less than this its own coil is still seen through the water there
const LIFTED = 6;
// the ripples pull half the rows a pixel aside, and one row in six is left to the water
const BANDS = [
  { rows: [0, 1], aside: 0 },
  { rows: [2, 3, 4], aside: 1 },
];
const RIPPLE = 6;
const RIPPLES_EVERY = 11;

const isMirrored = (game, { pool, x, y }) =>
  !pool.leap && !pool.swim && isInOpenPool(game, x) && rowAt(game, x) - y >= LIFTED;

const rowsOf =
  ({ x, line, first }, rows) =>
  (context) => {
    for (let down = 0; down < DEEP; down++) {
      if (rows.includes((down + first) % RIPPLE)) {
        context.rect(x - SIDES, line + down, SIDES * 2, 1);
      }
    }
  };

export function drawInMirror(painter, { game, view, fighter }) {
  if (!isMirrored(game, fighter)) {
    return;
  }

  const { x } = fighter;
  const line = Math.round(surfaceAt(game.terrain, x)) - raisedBy(fighter);
  const first = Math.floor(game.tickCount / RIPPLES_EVERY) % RIPPLE;
  drawInLake(painter, { game, stones: stonesOf({ game, view }) }, (sheet) => {
    for (const { rows, aside } of BANDS) {
      clipped(sheet, rowsOf({ x, line, first }, rows), () => {
        sheet.context.translate(0, line * 2);
        sheet.context.scale(1, -1);
        sheet.alpha(CLEAR);
        drawEnemyFrame(sheet, view.enemySheets, { ...frameOf(fighter), x: x + aside });
      });
    }

    sheet.alpha(1);
  });
}
