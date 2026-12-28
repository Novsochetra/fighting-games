import { FX_COLORS } from '../../art/fx-colors.js';
import { shake } from '../fx/camera-fx.js';
import { addSparks } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';

const GRAVITY = 0.13;
// from his mouth to the floor, long enough to read where each will fall
export const STONE_FLIES = 66;
const BURSTS_FOR = 5;
const DAMAGE = 9;

export function spitStone(game, { from, to, floor }) {
  const rise = (floor - from.y) / STONE_FLIES - (GRAVITY * STONE_FLIES) / 2;
  game.projectiles.push({
    kind: 'duskStone',
    ...from,
    to,
    floor,
    vy: rise,
    direction: Math.sign(to - from.x) || 1,
    speed: Math.abs(to - from.x) / STONE_FLIES,
    side: 'enemy',
    time: 0,
    damage: DAMAGE,
    hitTargets: new Set(),
  });
}

export const hasBurst = (stone) => stone.time >= STONE_FLIES;

function burst(game, stone) {
  Object.assign(stone, { x: stone.to, y: stone.floor, speed: 0 });
  addBurst(game, {
    sprite: 'hiveTitanBurst',
    x: stone.to,
    y: stone.floor,
    direction: stone.direction,
  });
  addSparks(game, {
    x: stone.to,
    y: stone.floor - 8,
    count: 6,
    color: FX_COLORS.gazeGold,
    speed: 2.4,
  });
  shake(game, 2, 6);
  game.io.sfx('hiveTitanThud', false, { x: stone.to });
}

export function flyStone(game, stone) {
  if (stone.time === STONE_FLIES) {
    burst(game, stone);
  }

  if (!hasBurst(stone)) {
    stone.vy += GRAVITY;
    stone.y += stone.vy;
  }

  stone.dead = stone.time >= STONE_FLIES + BURSTS_FOR;
}
