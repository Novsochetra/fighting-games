import { isYielding } from '../bosses/yield.js';
import { currentZone } from './mission.js';

const ARROW_TIME = 200;

// a zone whose gate stands past its boss's ground (`roadGoesOn`)
export const roadGoesOn = (game) => Boolean(currentZone(game)?.roadGoesOn);

export function openRoadOn(game) {
  if (!roadGoesOn(game) || isYielding(game)) {
    return;
  }

  const { right } = currentZone(game);
  if (game.arena.right !== right) {
    game.arena = { left: game.arena.left, right };
    game.goArrowTime = ARROW_TIME;
  }
}
