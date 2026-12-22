import { FX_COLORS } from '../../art/fx-colors.js';
import { addDust } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { flyLob, lob } from './lobs.js';

// where a brick leaves the Brick Hod's hand (hodman.png attack 4), in his own units (body-point.js)
export const BRICK = { release: { ahead: 14, up: 27 }, damage: 6 };

export function throwBrick(game, raider) {
  lob(game, raider, { kind: 'brick', ...BRICK });
  game.io.sfx('swingAxe', false, { vol: 0.5, x: raider.x, dir: raider.facing });
}

function shatter(game, { x, y }) {
  addBurst(game, { sprite: 'brickShards', x, y, scale: 1 });
  addDust(game, { x, y, count: 3, color: FX_COLORS.brickDust });
  game.io.sfx('break', false, { x, vol: 0.6 });
}

export const flyBrick = (game, brick) => flyLob(game, brick, shatter);
