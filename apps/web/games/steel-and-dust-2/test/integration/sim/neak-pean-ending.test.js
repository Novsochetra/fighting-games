import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { openReleasedRoad, openWholeRoad } from '../../../src/data/missions/road.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { ISLAND, across, itIsUp } from '../../support/false-naga-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const LONGEST = 1500;

// only on a road that another comes after does the hero run on through its door
beforeEach(() => {
  openReleasedRoad(['neakPean', 'pineRidge']);
  Math.random = seededRandom(2615);
});

afterEach(() => {
  openWholeRoad();
  Math.random = originalRandom;
});

const inAir = (vx, vy) => ({ airborne: true, vx, vy });

// where the hero is as it takes the last blow
const WAYS = [
  ['on the paving', 130, {}],
  ['in the air over it', 150, { y: 110, state: 'air', ...inAir(2, -3) }],
  ['over the open pool', 225, { y: 130, state: 'air', ...inAir(0, 2) }],
  ['thrown into it', 212, { y: 150, state: 'juggle', ...inAir(2, 1) }],
  ['on his back', 120, { state: 'down' }],
  ['up on the slab at the left', 14, { y: 120 }],
  ['up on the slab at the right', 186, { y: 120 }],
  ['on the far bank already', 290, {}],
];

// where the hero is once through the door and gone with no key held, or null if he never is
function doorReached(offset, way) {
  const { game, boss } = itIsUp({ hero: 130 });
  const { player } = game;
  const x = across(offset);
  Object.assign(player, { x, y: groundAt(game.terrain, x), stateTime: 0, ...way });
  knockOut(game, boss, 1);
  for (let ticks = 1; ticks <= LONGEST; ticks++) {
    runTicks(game, 1);
    if (game.gateRun?.phase === 'gone') {
      return player.x;
    }
  }

  return null;
}

describe('the end of the road, once the False Naga has taken the last blow', () => {
  it.each(WAYS)('takes the hero through the door by himself from where he is: %s', (...way) => {
    const [, offset, at] = way;
    const x = doorReached(offset, at);

    expect(x).not.toBeNull();
    expect(x).toBeGreaterThan(across(300));
    expect(x).toBeLessThan(ISLAND.right);
  });
});
