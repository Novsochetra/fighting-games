import { VIEW_WIDTH } from '../../../config.js';
import { GALLOP_VIEW } from '../../../data/gallop-run.js';
import { FRONTS } from '../../../data/gallop-fronts.js';
import { trait } from '../ambient/motion.js';
import { drawPiece } from './dress-pieces.js';

const SALT = 8800;
// half of the widest of them
const HALF = 39;

function beatOf({ marks }, way) {
  const passed = marks.filter((mark) => mark.way <= way);

  return passed[passed.length - 1] ?? marks[0];
}

const entryOf = (step) => FRONTS.first + step * FRONTS.every + trait(SALT + step, 0) * FRONTS.loose;

export function frontsIn(run) {
  const across = VIEW_WIDTH + HALF * 2;
  const shown = [];
  for (let step = 0; entryOf(step) <= run.way; step++) {
    const entry = entryOf(step);
    const gone = (run.way - entry) * FRONTS.rate;
    if (gone < across && !FRONTS.quiet.includes(beatOf(run, entry).field)) {
      const kind = FRONTS.kinds[step % FRONTS.kinds.length];
      shown.push({ ...kind, column: VIEW_WIDTH + HALF - gone });
    }
  }

  return shown;
}

export function drawFronts({ context }, { gallop, raft, pieces, tick }) {
  for (const { name, y, column } of frontsIn(gallop.run)) {
    const x = raft.x - GALLOP_VIEW.stern + column;
    drawPiece(context, pieces, { name, x, y, tick });
  }
}
