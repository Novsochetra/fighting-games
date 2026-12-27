import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { missionAt } from '../../../src/data/missions/index.js';
import { hop } from '../../../src/sim/brains/enemy/hop.js';
import { applyPhysics } from '../../../src/sim/fighters/physics.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createTerrainGame } from '../../support/terrain-game.js';

const FACE = 400;
const FAR_FACE = 600;
const RISE = 24;
// so near that his way to it in one tick of the hop is lost in rounding
const A_HAIR = 1e-13;

function raiderAtStep(x) {
  const game = createTerrainGame({
    ground: [
      [FACE, 0],
      [FACE, RISE],
      [FAR_FACE, RISE],
      [FAR_FACE, 0],
    ],
  });
  Object.assign(game.camera, { x: 200 });

  return { game, raider: spawnRaiderAt(game, 'grunt', { x, y: GROUND_Y }) };
}

function hopsUntilUp({ game, raider }, { faceX, toX }) {
  for (let hops = 1; hops <= 8; hops++) {
    hop(game, raider, { toX, faceX, rise: RISE });
    for (let i = 0; i < 200 && raider.airborne; i++) {
      applyPhysics(game, raider);
    }

    if (raider.y === GROUND_Y - RISE) {
      return hops;
    }
  }

  return null;
}

// a raider came to a stop a rounding error short of a step, and each hop at it carried him straight up and
// down again: he sprang there for good, and his wave was never beaten
describe('a raider a hair short of a step', () => {
  beforeEach(() => {
    missionAt(0).raidersFindAWay = true;
  });

  afterEach(() => {
    delete missionAt(0).raidersFindAWay;
  });

  it.each([
    ['from the left', FACE - A_HAIR, { faceX: FACE, toX: FACE + 10 }],
    ['from the right', FAR_FACE + A_HAIR, { faceX: FAR_FACE, toX: FAR_FACE - 10 }],
  ])('gets up onto it from a step back, %s', (_side, x, step) => {
    expect(hopsUntilUp(raiderAtStep(x), step)).toBeLessThanOrEqual(5);
  });

  it('springs on in one place on a road whose raiders are not said to find a way', () => {
    delete missionAt(0).raidersFindAWay;
    expect(hopsUntilUp(raiderAtStep(FACE - A_HAIR), { faceX: FACE, toX: FACE + 10 })).toBeNull();
  });
});
