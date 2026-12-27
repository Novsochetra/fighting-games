import { clamp } from '../../lib/math.js';
import { heroNear } from '../coop/heroes.js';
import { clearOfThumbs, onScreen } from '../fighters/arena-bounds.js';
import { groundAt } from '../stage/terrain.js';

// how much of the way to the hero the shadow of the stoop closes each tick, until it lies still
const FOLLOWS = 0.2;
// as near the edge as a body his size may stand (arena-bounds.js), or he would be moved as he lands
const EDGE = 39;

function castShadow(game, boss, shadow) {
  game.projectiles.push({
    kind: 'krutShadow',
    y: groundAt(game.terrain, shadow.x),
    direction: 1,
    speed: 0,
    side: boss.side,
    time: 0,
    boss,
    ...shadow,
  });
}

export const runShadow = (game, boss, { from, to, ticks }) =>
  castShadow(game, boss, { x: from, run: { from, to }, life: ticks });

// it follows the hero until `still` ticks before he lands
export const gatherShadow = (game, boss, { x, ticks, still }) =>
  castShadow(game, boss, { x, gather: { still }, life: ticks });

function runOn(shadow, { from, to }) {
  shadow.x = from + (to - from) * clamp(shadow.time / shadow.life, 0, 1);
}

function closeIn(game, shadow, { still }) {
  if (shadow.life - shadow.time > still) {
    const x = clearOfThumbs(game, onScreen(game, heroNear(game, shadow.x).x, EDGE));
    shadow.x += (x - shadow.x) * FOLLOWS;
  }

  if (shadow.boss.state === 'attack') {
    shadow.boss.ai.stoopAt = shadow.x;
  }
}

// a shadow goes with him: struck out of his move, he leaves none behind
export function moveShadow(game, shadow) {
  if (shadow.run) {
    runOn(shadow, shadow.run);
  } else {
    closeIn(game, shadow, shadow.gather);
  }

  shadow.y = groundAt(game.terrain, shadow.x);
  shadow.dead = shadow.time >= shadow.life || shadow.boss.state !== 'attack';
}
