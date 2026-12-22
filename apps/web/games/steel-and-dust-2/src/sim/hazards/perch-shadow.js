import { clamp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { arenaBounds } from '../fighters/arena-bounds.js';
import { groundAt } from '../stage/terrain.js';

// it follows a little slower than a hero runs, so it can be drawn off and left behind
const FOLLOW = 1.6;

export function castShadow(game, lion) {
  const x = heroNear(game, lion.x).x;
  game.projectiles.push({
    kind: 'perchShadow',
    x,
    y: groundAt(game.terrain, x),
    direction: 1,
    speed: 0,
    side: lion.side,
    time: 0,
    lion,
  });
}

export function followHeroBelow(game, shadow) {
  const { lion } = shadow;
  if (!lion.move?.waitsAt || lion.state !== 'attack') {
    shadow.dead = true;
    return;
  }

  const { min, max } = arenaBounds(game, lion);
  const gap = clamp(heroNear(game, shadow.x).x, min, max) - shadow.x;
  shadow.x += clamp(gap, -FOLLOW, FOLLOW);
  shadow.y = groundAt(game.terrain, shadow.x);
}
