import { FX_COLORS } from '../../art/fx-colors.js';
import { surfaceAt } from '../../data/missions/floods.js';
import { FALSE_NAGA_POINTS } from '../../data/enemies/false-naga-sheet.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { hashInt } from '../../lib/math.js';
import { isInOpenPool, pavingOf } from '../../sim/bosses/false-naga-places.js';
import { drawFxFrame } from '../fx/fx-sheets.js';
import { drawInLake, stonesOf } from './false-naga-lake.js';
import { clipOverPaving } from './false-naga-over-lake.js';
import { raisedBy } from './false-naga-pose.js';

const HALF_RING = FX_SPRITES.falseNagaFoam.frames / 2;
// a body this far down has gone through the ring
const GONE = 40;
// behind the paving the pool is seen over its top, and laps along it where it stands
const LAPS = -3;

function ringOf({ game, fighter }) {
  const { pool } = fighter;
  const isUp = pool?.seat && !pool.leap && !pool.swim && pool.sunk < GONE;
  if (!isUp) {
    return null;
  }

  const { x } = pool.seat;
  const y = isInOpenPool(game, x)
    ? surfaceAt(game.terrain, x) - raisedBy(fighter)
    : pavingOf(game).row + LAPS;

  return { x: Math.round(x), y };
}

function drawHalf(painter, { game, view, fighter }, first) {
  const at = ringOf({ game, fighter });
  if (!at || at.y === null) {
    return;
  }

  const { ticks } = FX_SPRITES.falseNagaFoam;
  const frame = first + (Math.floor(game.tickCount / ticks) % HALF_RING);
  const drawOn = (sheet) =>
    drawFxFrame(sheet, view.fxSheets, {
      name: 'falseNagaFoam',
      frame,
      x: at.x,
      y: Math.round(at.y),
    });
  // the torn stones reach into the open pool, and the ring goes round behind them
  if (isInOpenPool(game, at.x)) {
    drawInLake(painter, { game, stones: stonesOf({ game, view }) }, drawOn);

    return;
  }

  clipOverPaving(painter, game, { x: at.x, isOpen: false, stones: 0 }, () => drawOn(painter));
}

// the foam where the open pool cuts it: one half of the ring lies behind it, one before
export const drawFoamBehind = (painter, scene) => drawHalf(painter, scene, 0);
export const drawFoamBefore = (painter, scene) => drawHalf(painter, scene, HALF_RING);

const PERIOD = 24;
const WET = 80;

function drawDrop(painter, { x, top, line, age }) {
  const y = Math.round(top + 0.3 * age + 0.09 * age * age);
  if (y < line) {
    painter.use(age < 8 ? FX_COLORS.jadeFoam : FX_COLORS.foam);
    painter.rect(x, y, 1, Math.min(1 + (age >> 3), line - y));
  }
}

const lineAt = (game, x) =>
  isInOpenPool(game, x) ? Math.round(surfaceAt(game.terrain, x)) : pavingOf(game).row;

export function drawRunOff(painter, { game, fighter, y }) {
  const wet = fighter.dripping ?? 0;
  if (wet <= 0 || fighter.pool.leap) {
    return;
  }

  const line = lineAt(game, fighter.x);
  FALSE_NAGA_POINTS.sheds.forEach(({ ahead, up }, i) => {
    for (const turn of [0, 1]) {
      const beat = game.tickCount + i * 7 + turn * 12;
      const seed = hashInt(i * 31 + turn * 7 + Math.floor(beat / PERIOD) * 101) % 100;
      if (seed < (wet / WET) * 100) {
        const x = Math.round(fighter.x) + fighter.facing * ahead + (seed % 3) - 1;
        drawDrop(painter, { x, top: Math.round(y) - up, line, age: beat % PERIOD });
      }
    }
  });
}
