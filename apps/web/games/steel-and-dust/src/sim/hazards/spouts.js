import { depthAt, waterBehind } from '../../data/missions/floods.js';
import { heroNear } from '../coop/heroes.js';
import { onScreen } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { groundAt } from '../stage/terrain.js';

const SPOUT_DAMAGE = 12;
const EDGE = 18;
const DROPS_OFF = 8;
const SPOUT_HIT = { knockback: [1.4, -4.8], knockdown: true, hitstop: 7, hitstun: 22 };
// it strikes while it stands, frames 1 to 5 of its strip
const STANDS = [5, 24];
export const SPOUT_TICKS = 40;

// half as wide as the water boils before it bursts, and how far a spot may be moved to have that room
const ROOM = 14;
const MOVES = Array.from({ length: 15 }, (_, i) => [i * 2, i * -2]).flat();

const isLevel = (terrain, x) =>
  [x - ROOM, x + ROOM].every((side) => groundAt(terrain, side) === groundAt(terrain, x));

// water does not boil half over a step's edge: such a spot moves to the nearest level one
function roomFor(terrain, x) {
  const move = MOVES.find((aside) => isLevel(terrain, x + aside)) ?? 0;

  return x + move;
}

// a spot past the causeway's end, over the open flood, throws nothing up
const onPaving = (boss, y) => y <= boss.y + DROPS_OFF;

export function markSpouts(game, boss, { spots, delay, every }) {
  const { x } = heroNear(game, boss.x);
  spots.forEach((gap, i) => {
    const at = roomFor(game.terrain, Math.round(onScreen(game, x + gap, EDGE)));
    const y = groundAt(game.terrain, at);
    if (!onPaving(boss, y)) {
      return;
    }

    game.projectiles.push({
      kind: 'spout',
      x: at,
      y,
      under: depthAt(game.terrain, at, y),
      // the row of the water at the road's back, which throws it up while the paving is dry
      behind: waterBehind(game.terrain, at),
      direction: 1,
      speed: 0,
      side: boss.side,
      time: -(delay + i * every),
      damage: SPOUT_DAMAGE,
      hitTargets: new Set(),
    });
  });
}

export function burstSpout(game, spout) {
  if (spout.time === 0) {
    shake(game, 2, 8);
    game.io.sfx('splash', false, { x: spout.x });
  }
}

export const SPOUT_RULES = {
  spout: {
    range: SPOUT_TICKS,
    area: (spout) => ({ x: spout.x - 9, y: spout.y - 52, width: 18, height: 52 }),
    hit: SPOUT_HIT,
    enemyWeapon: 'none',
    armed: (spout) => spout.time >= STANDS[0] && spout.time < STANDS[1],
  },
};
