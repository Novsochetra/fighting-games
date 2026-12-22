import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';
import { RAFT, ferryGame } from '../../support/sambor-ferry.js';
import { SAMBOR, walk } from '../../support/sambor-route.js';

const originalRandom = Math.random;

const raftsOf = (game) => game.boats.filter((boat) => !boat.raiders);
const canoesOf = (game) => game.boats.filter((boat) => boat.raiders);
const raidersOf = (game) => game.fighters.filter((fighter) => fighter.side === 'enemy');

// the hero stands his ground and every raider falls the moment he stands on a deck
function sail(game, ticks, seen = () => {}) {
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    game.fighters = game.fighters.filter(
      (fighter) => fighter.side === 'player' || fighter.aboard || fighter.airborne,
    );
    seen(game);
    runTicks(game, 1);
  }
}

describe("Sambor Prei Kuk's ferry over the old moat", () => {
  beforeEach(() => {
    Math.random = seededRandom(13);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('is two rafts on one rope that cast off together once he steps aboard', () => {
    const game = ferryGame();
    const from = raftsOf(game).map((raft) => raft.x);
    sail(game, 60);

    expect(raftsOf(game).map((raft) => raft.kind)).toEqual(['spBrickRaft', 'spRaft']);

    raftsOf(game).forEach((raft, i) => expect(raft.x).toBeGreaterThan(from[i] + 20));
  });

  it('is boarded from canoes, slower than an engine boat, from both ends of it', () => {
    const game = ferryGame();
    const sides = new Set();
    let fastest = 0;
    let last = new Map();
    sail(game, 1100, () => {
      const now = new Map(canoesOf(game).map((canoe) => [canoe, canoe.x]));
      now.forEach((x, canoe) => {
        expect(canoe.kind).toBe('spCanoe');

        sides.add(canoe.side);
        fastest = Math.max(fastest, Math.abs(x - (last.get(canoe) ?? x)));
      });
      last = now;
    });

    expect([...sides].sort()).toEqual([-1, 1]);
    expect(fastest).toBeLessThanOrEqual(BOAT_KINDS.spCanoe.speed + 0.01);
  });

  it('beats its waves on the water and moors against the causeway in some eighteen seconds', () => {
    const game = ferryGame();
    let moored = null;
    sail(game, 1200, () => {
      moored ??= raftsOf(game).every((raft) => raft.x === raft.mooring) ? game.tickCount : null;
    });

    expect(moored).toBeLessThan(18 * 60);
    expect(raidersOf(game)).toEqual([]);
    expect(game.stage.zoneIndex).toBeGreaterThan(RAFT);
  });

  it('hangs back under the weight of raiders on its decks, so every wave is fought under way', () => {
    const game = ferryGame();
    const boardedAt = [];
    const landed = new Map();
    for (let i = 0; i < 45 * 60 && !raftsOf(game).every(({ x, mooring }) => x === mooring); i++) {
      game.player.hp = game.player.maxHp;
      const { waveIndex } = game.stage;
      const onDeck = raidersOf(game).filter(({ aboard, airborne }) => !aboard && !airborne);
      onDeck.forEach((raider) => landed.set(raider, landed.get(raider) ?? game.tickCount));
      boardedAt[waveIndex] ??= onDeck.length ? game.tickCount : undefined;
      // each raider holds out for some four seconds
      game.fighters = game.fighters.filter(
        (fighter) => !(game.tickCount - landed.get(fighter) > 240),
      );
      runTicks(game, 1);
    }

    const [, , third] = boardedAt;

    expect(third).toBeDefined();
    expect(game.tickCount - third).toBeGreaterThan(4 * 60);
  });

  it('is left on foot, over the second raft and up onto the causeway', () => {
    const game = ferryGame();
    sail(game, 1200);
    const bank = SAMBOR.zones[RAFT].left + 960;

    expect(walk(game, bank, { limit: 600 })).toBeGreaterThanOrEqual(bank);
    expect(game.player.hp).toBe(game.player.maxHp);
  });
});
