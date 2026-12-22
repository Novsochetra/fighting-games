import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createTerrainGame } from '../../support/terrain-game.js';
import { runTicks } from '../../support/test-game.js';

const DECK = 48;
const originalRandom = Math.random;

// the hero at x 150 and a Rope Hauler at 270 throwing his hook, each `rise` over the road
function hooked({ platforms, hero, hauler }) {
  const game = createTerrainGame({ length: 1200, platforms });
  Object.assign(game, { arena: { left: 0, right: 384 }, crates: [] });
  Object.assign(game.stage, { spawnQueue: [], waveIndex: 0, waveDelay: -99999 });
  Object.assign(game.player, { x: 150, y: GROUND_Y - hero });
  const raider = spawnRaiderAt(game, 'hauler', { x: 270, y: GROUND_Y - hauler });
  raider.facing = -1;
  startMove(game, raider, 'ropeHook');

  return { game, raider, hook: () => game.projectiles.find(({ kind }) => kind === 'chainHook') };
}

function runUntil(fight, state) {
  for (let i = 0; i < 160 && fight.hook()?.state !== state; i++) {
    runTicks(fight.game, 1);
  }

  expect(fight.hook()?.state).toBe(state);
}

const riseOf = ({ y }) => GROUND_Y - y;
const deck = (at, width) => ({ at, width, rise: DECK, kind: 'log' });

describe("a hero on the Rope Hauler's hook", () => {
  beforeEach(() => {
    Math.random = () => 0.5;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is dragged along the deck they both stand on, not down through it', () => {
    const fight = hooked({ platforms: [deck(100, 220)], hero: DECK, hauler: DECK });
    runUntil(fight, 'pull');
    for (let i = 0; i < 40; i++) {
      runTicks(fight.game, 1);
      expect(riseOf(fight.game.player)).toBeGreaterThanOrEqual(DECK);
    }

    runTicks(fight.game, 20);

    expect(fight.game.player.hp).toBeLessThan(fight.game.player.maxHp);
  });

  it('is pulled across a gap between two decks on the line', () => {
    const fight = hooked({ platforms: [deck(100, 80), deck(220, 100)], hero: DECK, hauler: DECK });
    runUntil(fight, 'held');

    expect(fight.game.player.x).toBeGreaterThan(220);
    expect(riseOf(fight.game.player)).toBe(DECK);
  });

  it.each([
    ['up onto his deck', { platforms: [deck(200, 120)], hero: 0, hauler: DECK }, DECK],
    ['down off a deck to him', { platforms: [deck(100, 80)], hero: DECK, hauler: 0 }, 0],
  ])('is brought %s', (_, spot, rise) => {
    const fight = hooked(spot);
    runUntil(fight, 'held');
    runTicks(fight.game, 4);

    expect(riseOf(fight.game.player)).toBe(rise);
  });

  it('slips off it when somebody else knocks him down, and the hauler stands down', () => {
    const fight = hooked({ hero: 0, hauler: 0 });
    runUntil(fight, 'pull');
    const { game, raider } = fight;
    const other = spawnRaiderAt(game, 'grunt', { x: 130, y: GROUND_Y });
    const move = { damage: 6, knockback: [2, -2], knockdown: true, hitstop: 4, hitstun: 20 };
    applyHit(game, { attacker: other, target: game.player, move, x: 150, y: GROUND_Y - 16 });
    other.removed = true;
    runTicks(game, 6);

    expect(fight.hook()).toBeUndefined();
    expect(game.player.state).toBe('juggle');

    runTicks(game, 24);

    expect(raider.state).not.toBe('attack');
  });

  it('stays on it through a light blow, reeling all the way in', () => {
    const fight = hooked({ hero: 0, hauler: 0 });
    runUntil(fight, 'pull');
    const { game } = fight;
    game.player.stateTime = 2;
    runTicks(game, 6);

    expect(fight.hook().state).toBe('pull');
    expect(game.player.state).toBe('hurt');
  });
});
