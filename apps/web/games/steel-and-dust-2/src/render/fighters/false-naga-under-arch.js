import { pavingOf } from '../../sim/bosses/false-naga-places.js';
import { drawEnemyFrame } from './enemy-sprites.js';
import { STONES } from './false-naga-over-lake.js';
import { frameOf } from './false-naga-pose.js';
import { rowInArch } from './false-naga-under-water.js';
import { clipped } from './false-naga-waters.js';

const DEEP = 90;

// what of it lies under the paving is seen through its arches: the stones are laid over it, so the
// arch itself is what cuts it off, and it is in the lake there from its vault down
export function drawThroughArch(painter, { game, view, fighter }) {
  const { left, right, row } = pavingOf(game);
  const under = (context) => context.rect(left, row + STONES, right - left, DEEP);
  clipped(painter, under, () =>
    drawEnemyFrame(painter, view.enemySheets, { ...frameOf(fighter), y: rowInArch(game, fighter) }),
  );
}
