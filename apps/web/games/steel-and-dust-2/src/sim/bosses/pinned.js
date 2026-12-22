import { startMove } from '../fighters/actions.js';
import { isStone } from './stone.js';

// a boss shrugs a blow off, so one that a falling pier or block lands on is held under it by a move
// of his own (`crushed` in his type), unless he is stone himself
export function pinUnder(game, target) {
  const { crushed } = target.def;
  if (!crushed || target.state === 'ko' || isStone(target)) {
    return;
  }

  Object.assign(target, { vx: 0, vy: 0 });
  startMove(game, target, crushed);
}
