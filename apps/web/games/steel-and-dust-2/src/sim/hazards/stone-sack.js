import { COLORS } from '../../art/colors.js';
import { addDust, addSparks } from '../fx/particles.js';
import { floorBelow } from '../stage/terrain.js';

const GRAVITY = 0.16;
const SACK_HIT = { knockback: [2.4, -2.2], hitstop: 6, hitstun: 20 };

export const QUARRY_RULES = {
  stoneSack: {
    range: 200,
    area: (shot) => ({ x: shot.x - 4, y: shot.y - 4, width: 8, height: 8 }),
    hit: SACK_HIT,
    enemyWeapon: 'hammer',
    breaksOnHit: true,
  },
};

function spill(game, sack, floor) {
  sack.dead = true;
  sack.y = floor;
  addSparks(game, { x: sack.x, y: floor - 4, count: 8, color: COLORS.cream, speed: 2 });
  addDust(game, { x: sack.x, y: floor, count: 7, color: COLORS.smoke });
  game.io.sfx('break', false, { vol: 0.45, x: sack.x });
}

export function flySack(game, sack) {
  const floor = floorBelow(game.terrain, sack.x, sack.y);
  sack.y += sack.vy;
  sack.vy += GRAVITY;
  if (sack.y >= floor - 3) {
    spill(game, sack, floor);
  }
}
