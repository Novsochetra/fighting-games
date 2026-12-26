import { describe, expect, it } from 'vitest';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { indexOf } from '../../support/river-crew.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { runTicks } from '../../support/test-game.js';

const POOLS = indexOf('pools');
// over the deep of the first pool, and a hero on the wall past it
const OVER_THE_DEEP = 300;
const ON_THE_WALL = 380;
const DROWNS_WITHIN = 40;
const GONE_WITHIN = 200;

function struckOnHisWayIn(fields) {
  const { game, zone } = routeGame('neakPean', POOLS);
  startAt(game, zone.left + ON_THE_WALL);

  const x = zone.left + OVER_THE_DEEP;
  const slinger = spawnRaiderAt(game, 'sling', { x, y: groundAt(game.terrain, x) });
  Object.assign(slinger, { entering: true, swims: true, ...fields });

  return { game, slinger };
}

// the pool's own wave is kept away, so only he is in it
function run(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.stage.spawnQueue = [];
    runTicks(game, 1);
  }
}

describe('a raider struck as he swims in to the Four Pools', () => {
  it.each([
    ['thrown into the air', { state: 'juggle', airborne: true, vy: -2.5, y: 184 - 56 }],
    ['made to flinch', { state: 'hurt', stateTime: 20 }],
    ['knocked out', { state: 'ko', airborne: true, vy: -2.5, hp: 0, y: 184 - 56 }],
  ])('goes under and is gone, %s, and does not hang over the water for ever', (_, fields) => {
    const { game, slinger } = struckOnHisWayIn(fields);
    run(game, DROWNS_WITHIN);

    expect(slinger.state).toBe('ko');

    run(game, GONE_WITHIN - DROWNS_WITHIN);

    expect(game.fighters).not.toContain(slinger);
  });

  it('swims on while nobody strikes him', () => {
    const { game, slinger } = struckOnHisWayIn({ state: 'walk' });
    run(game, 2);

    expect(slinger).toMatchObject({ entering: true, swims: true });
  });
});
