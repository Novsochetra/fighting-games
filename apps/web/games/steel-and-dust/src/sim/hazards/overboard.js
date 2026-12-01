import { COLORS } from '../../art/colors.js';
import { LAKE } from '../../data/boats.js';
import { knockOut } from '../combat/knock-out.js';
import { addFloatText } from '../fx/effects.js';

// a raider swept off a deck goes straight under the swell, where the lake takes it (moat.js),
// rather than tumbling onto the next boat
export function throwOverboard(game, raider, { direction, bonus }) {
  if (raider.state !== 'ko') {
    knockOut(game, raider, direction);
    game.score += bonus;
    addFloatText(game, { x: raider.x, y: raider.y - 48, text: 'Overboard!', color: COLORS.gold });
  }

  Object.assign(raider, { y: LAKE.level, vx: 0, vy: 1, airborne: true });
}

export const isRaider = (fighter) => fighter.side === 'enemy' && !fighter.def.boss;
