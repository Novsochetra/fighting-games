import { FX_COLORS } from '../../art/fx-colors.js';
import { DEADWOOD_CLOUDS, DEADWOOD_SPLINTERS } from '../../data/deadwood-fall.js';
import { floorBelow } from '../stage/terrain.js';
import { burst } from './cloud-burst.js';
import { fxBetween, fxRandom } from './fx-random.js';

const LIFE = 96;
const SHIFT = 3;

// one that is `late` waits unseen where it breaks off
export function throwSplinter(game, { late = 0, ...flight }) {
  const life = LIFE - Math.floor(fxBetween(game, 0, 34));
  const curl = fxRandom(game) < DEADWOOD_SPLINTERS.curls;

  game.particles.push({
    kind: 'deadwood',
    ...flight,
    wait: late,
    shape: curl ? 'curl' : 'sliver',
    size: Math.floor(fxBetween(game, 0, 3)),
    turn: Math.floor(fxBetween(game, 0, 8)),
    spin: fxRandom(game) < 0.5 ? -1 : 1,
    bounced: false,
    resting: false,
    life: life + late,
    maxLife: life,
    tones: FX_COLORS.deadwoodSplinters[Math.floor(fxBetween(game, 0, 3))],
  });
}

const pointAt = (topple, along) => topple.x + topple.direction * topple.length * (1 - along);

function raiseCloud(game, topple, { along, up, delay, onFloor, front, turned, sprite }) {
  const x = Math.round(pointAt(topple, along) + fxBetween(game, -SHIFT, SHIFT));
  const line = onFloor ? floorBelow(game.terrain, x, topple.y + 1) : topple.y;
  const direction = turned ? -topple.direction : topple.direction;

  burst(game, { sprite, x, y: line - up, delay, direction, behind: !front });
}

// more of them near the crown: to the power of 1.75, by roots as `**` rounds its last bit otherwise on
// another processor and a recorded run must replay on all
const nearCrown = (share) => share * Math.sqrt(share * Math.sqrt(share));

function breakOff(game, topple) {
  const along = nearCrown(fxRandom(game));
  const { late, over } = DEADWOOD_SPLINTERS;

  throwSplinter(game, {
    x: pointAt(topple, along) + fxBetween(game, -6, 6),
    y: topple.y - fxBetween(game, -4, over) * (1 - along * 0.6),
    vx: topple.direction * fxBetween(game, -1.9, 1.5),
    vy: -fxBetween(game, 0.6, 4.6),
    late: Math.floor(along * late + fxBetween(game, 0, 3)),
  });
}

export function burstDeadwood(game, topple) {
  DEADWOOD_CLOUDS.forEach((cloud) => raiseCloud(game, topple, cloud));

  for (let i = 0; i < DEADWOOD_SPLINTERS.count; i++) {
    breakOff(game, topple);
  }
}
