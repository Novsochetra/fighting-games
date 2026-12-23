import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { createFences } from '../../../src/sim/hazards/fences.js';
import { entrySpot } from '../../../src/sim/stage/entry-spots.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { floorBelow } from '../../../src/sim/stage/terrain.js';
import { tick } from '../../../src/sim/tick.js';
import { clearedZone } from '../../support/beng-mealea-route.js';
import { restoreRandom, watch, waveCalled } from '../../support/beng-mealea-waves.js';

const ON_THE_SHELF = 96;
const TEN_SECONDS = 600;
const PAST_THE_CAMP = 800;
const LAST_WAVE = 3;

function lastThorns() {
  const { game, zone } = clearedZone('passages');
  const fence = game.fences.filter(({ x }) => x > zone.left && x < zone.right)[0];
  fence.hits = 0;
  game.arena = { left: zone.left, right: zone.right };

  return { game, zone, fence };
}

function runRight(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.input.held.right = true;
    game.fighters = [game.player];
    tick(game);
  }
}

afterEach(restoreRandom);

// Bug: the shelf over the last thorns is there for whoever would sooner climb than cut, but the fence shut
// the road at every height, so a hero ran against nothing on it for good.
describe('the shelf over the last thorns of the Passages', () => {
  it('leads over them', () => {
    const { game, fence } = lastThorns();
    Object.assign(game.player, { x: fence.x - 26, y: ON_THE_SHELF, airborne: false });
    game.camera.x = fence.x - 200;
    runRight(game, 60);

    expect(game.player.x).toBeGreaterThan(fence.x + 30);
    expect(fence.hits).toBe(0);
  });

  it('leaves them shut to whoever comes along the floor', () => {
    const { game, fence } = lastThorns();
    const x = fence.x - 26;
    Object.assign(game.player, { x, y: floorBelow(game.terrain, x, 130), airborne: false });
    game.camera.x = fence.x - 200;
    runRight(game, 60);

    expect(game.player.x).toBeLessThan(fence.x);
  });
});

// Bug: the stakes a Thorn Bearer left on the way in turned the last wave round to the end wall beyond the
// hoist, or held whoever came in past them where he was, and the wave never ended.
describe('the stakes a Thorn Bearer left on the way of the last wave', () => {
  let game;

  beforeEach(() => {
    ({ game } = waveCalled('passages', LAST_WAVE, { x: PAST_THE_CAMP }));
    game.fences.forEach((one) => Object.assign(one, { hits: FENCE.hits }));
    const x = game.camera.x + 60;
    const [fence] = createFences([{ x, y: floorBelow(game.terrain, x, 130) }]);
    game.fences.push({ ...fence, hits: FENCE.hits - 2, hurdle: true });
  });

  it('do not turn it round: it still comes in from the left', () => {
    expect(entrySpot(game, -1, ENEMY_TYPES.knife).side).toBe(-1);
  });

  it('do not hold it: everyone gets at the hero', () => {
    const raiders = watch(game, TEN_SECONDS).filter(({ raider }) => raider.state !== 'ko');
    const far = raiders.filter(({ raider }) => raider.x < game.camera.x + 60);

    expect(raiders.length).toBeGreaterThan(2);
    expect(far.map(({ kind }) => kind)).toEqual([]);
  });
});
