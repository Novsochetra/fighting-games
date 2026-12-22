import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { missionAt } from '../../../src/data/missions/index.js';
import { missionEnemyKinds } from '../../../src/data/missions/mission-enemies.js';
import { orderOf } from '../../../src/sim/bosses/pair-orders.js';
import { isTurnedToStone } from '../../../src/sim/bosses/pair-state.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import {
  SAMBOR_INDEX,
  WAKES_AFTER,
  arriveOnTerrace,
  standOff,
} from '../../support/lion-terrace.js';
import { seededRandom } from '../../support/seeded-random.js';
import { press, release, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

function runUntil(game, reached, limit = 1500) {
  for (let tick = 0; tick < limit; tick++) {
    if (reached()) {
      return tick;
    }

    runTicks(game, 1);
  }

  return null;
}

const isIn = (lion, id) => () => lion.move?.id === id;
const healHero = (game) => {
  game.player.hp = game.player.maxHp;
};

beforeEach(() => {
  Math.random = seededRandom(5);
});
afterEach(() => {
  Math.random = originalRandom;
});

describe('the pair asleep', () => {
  it('sits three quiet seconds with no bar, no banner and no raiders, then the Roarer wakes alone', () => {
    const { game, lead, twin } = arriveOnTerrace();
    game.banner = null;
    runTicks(game, WAKES_AFTER - 5);

    expect(game.boss).toBeNull();
    expect(game.banner).toBeNull();
    expect([lead, twin].every(isTurnedToStone)).toBe(true);

    runTicks(game, 10);

    expect(game.boss).toBe(lead);
    expect(game.banner.text).toBe('Singha');
    expect(lead.move.id).toBe('lionWake');
    expect(isTurnedToStone(twin)).toBe(true);
  });

  it('calls no raider onto the terrace, however long the fight', () => {
    const { game } = arriveOnTerrace();
    for (let i = 0; i < 1600; i++) {
      healHero(game);
      runTicks(game, 1);
    }

    expect(game.fighters.map((fighter) => fighter.kind)).toEqual([
      'player',
      'singha',
      'singhaMoss',
    ]);
    expect(game.stage.spawnQueue).toEqual([]);
  });

  it('brings both sheets with it, though the road names only one of them', () => {
    expect(missionAt(SAMBOR_INDEX).boss).toBe('singha');
    expect([...missionEnemyKinds(SAMBOR_INDEX)]).toEqual(
      expect.arrayContaining(['singha', 'singhaMoss']),
    );
  });
});

describe('the pair above half health', () => {
  it('changes places in time: the stone one wakes, they cross, and the tired one is stone', () => {
    const { game, lead, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    lead.ai.pair.changeAt = game.tickCount;

    expect(
      runUntil(game, () => [lead, twin].every((lion) => lion.move?.id === 'lionCross')),
    ).not.toBeNull();
    expect(lead.moveTime).toBe(twin.moveTime);
    expect(runUntil(game, () => isTurnedToStone(lead))).not.toBeNull();
    expect(isTurnedToStone(twin)).toBe(false);
  });

  it('changes sooner once enough of the bar is gone', () => {
    const { game, lead, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    lead.hp = 0.85 * lead.maxHp;

    expect(runUntil(game, () => !isTurnedToStone(twin), 60)).not.toBeNull();
  });
});

describe('the pair at half health', () => {
  it('wakes whichever is stone, for good, and the Roarer roars', () => {
    const { game, lead, twin } = arriveOnTerrace();
    runTicks(game, WAKES_AFTER + 80);
    lead.hp = 0.49 * lead.maxHp;

    expect(runUntil(game, isIn(lead, 'lionWakeRoar'), 300)).not.toBeNull();

    for (let i = 0; i < 2000; i++) {
      healHero(game);
      lead.hp = Math.max(lead.hp, 0.45 * lead.maxHp);
      runTicks(game, 1);

      expect([lead, twin].some(isTurnedToStone) && i > 60).toBe(false);
    }
  });
});

// the damage the hero takes over the crossing, jumping `leapsAt` ticks after the two crouch, or not
function crossWith({ heroAt, leapsAt }) {
  const scene = standOff({ heroAt });
  const { game, lead } = scene;
  lead.ai.pair.order = orderOf('cross');
  runUntil(game, isIn(lead, 'lionCross'));
  for (let tick = 0; tick < 100; tick++) {
    if (tick === leapsAt) {
      press(game, 'jump');
    }

    if (tick === leapsAt + 12) {
      release(game, 'jump');
    }

    runTicks(game, 1);
  }

  return game.player.maxHp - game.player.hp;
}

describe('the crossing pounce', () => {
  // they used to spring to their ends in turn, over and over, each walking off as it waited
  it('begins as soon as both are free, each standing at its end until then', () => {
    const { game, lead, twin } = standOff({ leadAt: 40, twinAt: 200, heroAt: 150 });
    startMove(game, lead, 'lionRoar');
    lead.ai.pair.order = orderOf('cross');
    const roaring = moveLength(lead.move);

    expect(runUntil(game, isIn(twin, 'lionCross'), roaring + 5)).not.toBeNull();
    expect(isIn(lead, 'lionCross')()).toBe(true);
  });

  it('is cleared by one jump where the two meet, over a window a player can hit', () => {
    const clears = [36, 38, 40, 42, 44, 46].map((leapsAt) => crossWith({ heroAt: 192, leapsAt }));
    expect(clears).toEqual([0, 0, 0, 0, 0, 0]);
  });

  it('bowls over a hero who stands there once, not twice', () => {
    expect(crossWith({ heroAt: 192 })).toBe(14);
  });
});

function roarAndLeap(act) {
  const { game, lead, twin } = standOff({ leadAt: 320, twinAt: 60, heroAt: 150 });
  lead.ai.pair.order = orderOf('leap');

  expect(runUntil(game, isIn(lead, 'lionCall'))).not.toBeNull();
  expect(twin.move.id).toBe('lionPerch');

  for (let tick = 0; tick < 130; tick++) {
    act(game, tick);
    runTicks(game, 1);
  }

  return game.player.maxHp - game.player.hp;
}

function jumpAt(game, tick, when) {
  if (tick === when) {
    press(game, 'jump');
  }

  if (tick === when + 12) {
    release(game, 'jump');
  }
}

describe('the roar and leap', () => {
  it('catches a hero who jumps the wave on the spot', () => {
    expect(roarAndLeap((game, tick) => jumpAt(game, tick, 58))).toBeGreaterThan(0);
  });

  it('misses one who jumps it and moves on', () => {
    const damage = roarAndLeap((game, tick) => {
      jumpAt(game, tick, 52);
      game.input.held.right = tick > 50 && tick < 90;
    });
    expect(damage).toBe(0);
  });
});

describe('the trial of the stair', () => {
  it('is three rounds of it, and leaves both spent and open to blows', () => {
    const { game, lead, twin } = standOff({ share: 0.39 });
    Object.assign(lead.ai, { kit: { readyAt: {}, ultReadyAt: 0, chain: null, opened: true } });
    lead.ai.cooldown = 0;
    const drops = new Set();
    const spent = () => {
      healHero(game);
      if (twin.move?.id === 'lionDrop') {
        drops.add(lead.ai.pair.order.round ?? 0);
      }

      return [lead, twin].every((lion) => lion.move?.id === 'lionSpent');
    };

    expect(runUntil(game, isIn(lead, 'lionTrial'), 60)).not.toBeNull();
    expect(runUntil(game, spent)).not.toBeNull();
    expect([...drops]).toEqual([0, 1, 2]);
    expect(lead.move.exposed && twin.move.exposed).toBe(true);
  });
});
