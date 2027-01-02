import { smoothstep } from '../../lib/math.js';
import { showFx, sparks } from '../bosses/siege-brute/dust.js';
import { groundAt } from '../stage/terrain.js';

const SPEED = 4.8;
const DAMAGE = 4;
// it comes down from the gun's mouth to its lane over so much of its way
const SINKS = 46;
const AHEAD = 8;

export function fireBullet(game, { from, direction, lane }) {
  game.projectiles.push({
    ...{ kind: 'siegeBullet', side: 'enemy', x: from.x, y: from.y, direction, speed: SPEED },
    ...{ from, lane, time: 0, damage: DAMAGE, hitTargets: new Set() },
  });
}

export function breakBullet(game, { x, y, direction }) {
  showFx(game, { sprite: 'siegeHit', x, y, direction: -direction });
  sparks(game, { x, y, count: 6 });
}

export function flyBullet(game, bullet) {
  const { from, lane, direction } = bullet;
  const gone = Math.abs(bullet.x - from.x);
  bullet.y = from.y + (lane - from.y) * smoothstep(Math.min(1, gone / SINKS));
  if (groundAt(game.terrain, bullet.x + direction * AHEAD) < bullet.y) {
    bullet.dead = true;
    breakBullet(game, bullet);
    game.io.sfx('siegeChips', false, { x: bullet.x });
  }
}
