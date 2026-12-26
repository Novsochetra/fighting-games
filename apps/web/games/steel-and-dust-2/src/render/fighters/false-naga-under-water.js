import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_HEIGHT } from '../../config.js';
import { pavingOf, waterLines } from '../../sim/bosses/false-naga-places.js';
import { drawEnemyFrame } from './enemy-sprites.js';
import { drawInLake, stonesOf } from './false-naga-lake.js';
import { isInOpen } from './false-naga-over-lake.js';
import { frameOf, raisedBy } from './false-naga-pose.js';
import { clipped } from './false-naga-waters.js';

// what the paving hides of it comes out again under its arches: its coil lies in the lake there, the top
// of it at the line of the water behind, till it goes down
const COIL_IN_ARCH = 19;

export const rowInArch = (game, fighter) =>
  isInOpen(game, fighter)
    ? fighter.y
    : pavingOf(game).row + COIL_IN_ARCH + raisedBy(fighter) + Math.max(0, fighter.pool.sunk);

// the lake takes it row by row: darker first, then none of it is left this far under its line
const LOST = 13;
const CLEAR = 1;

function sink({ context }, { from, to, line }) {
  const wash = (blend, stops) => {
    const depth = context.createLinearGradient(0, line, 0, line + LOST);
    stops.forEach(([row, color]) => depth.addColorStop(row / LOST, color));
    context.globalCompositeOperation = blend;
    context.fillStyle = depth;
    context.fillRect(from, line, to - from, VIEW_HEIGHT - line);
  };
  const [near, far] = FX_COLORS.falseNagaSunk;
  wash('source-atop', [
    [0, near],
    [LOST * 0.6, far],
  ]);
  wash('destination-out', [
    [CLEAR, 'rgba(0, 0, 0, 0)'],
    [LOST, 'rgba(0, 0, 0, 1)'],
  ]);
  context.globalCompositeOperation = 'source-over';
}

export function drawUnderWater(painter, scene) {
  const { game, view, fighter } = scene;
  const { right } = pavingOf(game);
  drawInLake(painter, { game, stones: stonesOf(scene) }, (sheet) => {
    for (const water of waterLines(game)) {
      const { from, to, line } = water;
      const y = to <= right ? rowInArch(game, fighter) : fighter.y;
      const under = (context) => context.rect(from, line, to - from, VIEW_HEIGHT - line);
      clipped(sheet, under, () => {
        drawEnemyFrame(sheet, view.enemySheets, { ...frameOf(fighter), y });
        sink(sheet, water);
      });
    }
  });
}
