import { describe, expect, it } from 'vitest';
import { FLOOD } from '../../../src/data/flood.js';
import { floodAt } from '../../../src/data/missions/floods.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { press, runTicks } from '../../support/test-game.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const shrine = mission.zones.findIndex((zone) => zone.scene === 'shrine');

const dryBanks = ({ terrain }) =>
  terrain.floods
    .filter(({ basin, zone, from }) => basin && zone === shrine && !floodAt(terrain, from - 1))
    .map(({ from }) => from);

// steps in from every fifth of a pixel short of the water, on every tick a ring may be stirred
function stepIn(game, from) {
  for (let short = 0; short < 4; short += 0.2) {
    for (let tick = 0; tick < FLOOD.ringEvery; tick++) {
      startAt(game, from - short);
      Object.assign(game.player, { animTime: tick, vx: 2, state: 'run' });

      expect(() => runTicks(game, 1), `${from}: ${short} short, tick ${tick}`).not.toThrow();
    }
  }
}

// the wade takes back part of the step that brought him in, which may put him on the dry floor beside
// it again, where no water is to be stirred
describe('the first step into a basin with dry road before it', () => {
  it('is taken wherever it falls, and whatever tick it falls on', () => {
    const { game } = routeGame('phnomBanan', shrine);
    const banks = dryBanks(game);
    expect(banks.length).toBeGreaterThan(0);

    press(game, 'right');
    for (const from of banks) {
      stepIn(game, from);
    }
  });
});
