import { FX_COLORS } from '../../art/fx-colors.js';
import { addDust } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { flyLob, lob } from './lobs.js';

// where a fig leaves the Fig Monkey's hand (macaque.png attack 3), in its own units (body-point.js)
export const FIG = { release: { ahead: 5, up: 8 }, damage: 4 };

export function throwFig(game, monkey) {
  lob(game, monkey, { kind: 'figFruit', ...FIG });
  game.io.sfx('swingSpear', false, { vol: 0.4, x: monkey.x, dir: monkey.facing });
}

function splatter(game, { x, y }) {
  addBurst(game, { sprite: 'figPulp', x, y, scale: 1 });
  addDust(game, { x, y, count: 2, color: FX_COLORS.figPulp });
  game.io.sfx('splat', false, { x, vol: 0.5 });
}

export const flyFig = (game, fig) => flyLob(game, fig, splatter);
