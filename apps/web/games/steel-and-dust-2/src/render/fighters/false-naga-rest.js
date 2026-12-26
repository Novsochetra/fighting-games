import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { activeEnd } from '../../data/moves/define-move.js';

const HUSH = { deep: 0.56, eases: 12 };
const MARGIN = 8;

export const isResting = ({ state, move, moveTime }) =>
  state === 'attack' &&
  Boolean(move.leant) &&
  moveTime >= move.startup &&
  moveTime < activeEnd(move);

// everything behind it goes quiet and dark for as long as it lies overheated on the stones: seen at no
// other time, it says that every blow counts double now
export function drawHush(painter, { fighter, cameraX }) {
  if (!isResting(fighter)) {
    return;
  }

  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'multiply';

  const { move, moveTime } = fighter;
  const since = moveTime - move.startup;
  const left = activeEnd(move) - moveTime;
  const share = Math.min(1, since / HUSH.eases, left / HUSH.eases);
  painter.alpha(HUSH.deep * share).use(FX_COLORS.lakeDusk);
  painter.rect(cameraX - MARGIN, -MARGIN, VIEW_WIDTH + MARGIN * 2, VIEW_HEIGHT + MARGIN * 2);
  context.restore();
  painter.alpha(1);
}
