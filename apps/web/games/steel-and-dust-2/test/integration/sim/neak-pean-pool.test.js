import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { FLOOD } from '../../../src/data/flood.js';
import { MOAT } from '../../../src/data/moat.js';
import { depthAt } from '../../../src/data/missions/floods.js';
import { FULL } from '../../../src/data/missions/specs/25-neak-pean-pools-ground.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { indexOf, mission } from '../../support/river-crew.js';
import { routeGame, startAt, step } from '../../support/route-walker.js';
import { press, tap } from '../../support/test-game.js';

const ISLAND = mission.zones.length - 1;
const POOLS = indexOf('pools');
// the pool between the paving the False Naga is fought on and the gate's kerb
const PAVING_END = 200;
const TREAD = 248;
const KERB = 264;
const LONGEST_JUMP = 90;

function jumpFrom(from, side) {
  const { game, at } = routeGame('neakPean', ISLAND);
  startAt(game, at(from));

  const { player } = game;
  const { hp } = player;
  press(game, side);
  tap(game, 'jump');
  for (let i = 0; i < LONGEST_JUMP && (player.airborne || i < 4); i++) {
    step(game);
  }

  return { landed: player.x - at(0), dry: player.hp === hp };
}

const madeFrom = (from, to, side) =>
  Array.from({ length: to - from }, (_, i) => from + i).filter((x) => jumpFrom(x, side).dry);

describe("the pool beside the False Naga's paving", () => {
  it('is jumped to the gate from the last two blocks of the paving', () => {
    expect(madeFrom(PAVING_END - 32, PAVING_END, 'right')).toHaveLength(32);
  });

  it('is jumped back from all but the very foot of the kerb on the tread before it', () => {
    expect(madeFrom(TREAD, KERB - 2, 'left')).toHaveLength(KERB - 2 - TREAD);
    expect(jumpFrom(TREAD + 8, 'left').landed).toBeLessThanOrEqual(PAVING_END);
  });

  it('has that tread just under its water, waded and never swum', () => {
    const { game, at } = routeGame('neakPean', ISLAND);
    const x = at(TREAD + 8);
    const depth = depthAt(game.terrain, x, groundAt(game.terrain, x));

    expect(depth).toBeGreaterThan(0);
    expect(depth).toBeLessThanOrEqual(FLOOD.wade);
  });

  it.each([PAVING_END + 6, (PAVING_END + TREAD) / 2, TREAD - 6])(
    'gives whoever falls in at %i back to the paving, where the fight is',
    (offset) => {
      const { game, at } = routeGame('neakPean', ISLAND);
      startAt(game, at(100));
      const { player } = game;
      Object.assign(player, { x: at(offset), y: 150, vy: 2, airborne: true, state: 'air' });
      step(game, 12);

      expect(player.airborne).toBe(false);
      expect(player.x).toBeLessThan(at(PAVING_END));
      expect(player.x).toBeGreaterThan(at(PAVING_END - 40));
    },
  );
});

function fallIn(zone, offset) {
  const { game, at } = routeGame('neakPean', zone);
  startAt(game, at(100));
  const { player } = game;
  const { hp } = player;
  Object.assign(player, { x: at(offset), y: 150, vy: 2, airborne: true, state: 'air' });
  step(game, 20);

  return hp - player.hp;
}

describe('a fall into the water', () => {
  it('costs half beside the False Naga, whose blows throw him in, of what it costs on the road', () => {
    expect(fallIn(ISLAND, (PAVING_END + TREAD) / 2)).toBe(MOAT.heroDamage / 2);
    expect(fallIn(POOLS, 340)).toBe(MOAT.heroDamage);
  });
});

describe('the four pools', () => {
  it('keep the water in the round one, which has no way up out of its bed, for every wave', () => {
    const { game, at } = routeGame('neakPean', POOLS);
    const round = game.terrain.floods.find(({ basin, from }) => basin && from === at(720));

    expect(new Set(round.levels)).toEqual(new Set([GROUND_Y - FULL]));
  });
});
