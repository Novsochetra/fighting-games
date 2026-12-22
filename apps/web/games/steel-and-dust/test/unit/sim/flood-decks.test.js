import { describe, expect, it } from 'vitest';
import { floatingDecks, rideDecks } from '../../../src/sim/hazards/flood-decks.js';
import { createFloodGame, rowAt } from '../../support/flood-game.js';

function raftGame() {
  const { game, flood, hero } = createFloodGame(-8);
  const laid = { x: 316, y: 184, width: 32, kind: 'raft', floats: 8, sinks: 20 };
  game.terrain = { ...game.terrain, platforms: floatingDecks([laid]) };
  Object.assign(hero, { x: 330, y: 184, airborne: false, state: 'idle' });

  return { game, flood, hero, raft: game.terrain.platforms[0], laid };
}

function ride(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    rideDecks(game);
  }
}

describe('a deck that floats', () => {
  it('is lifted by the water with whoever stands on it, and never the road it was laid from', () => {
    const { game, flood, hero, raft, laid } = raftGame();
    flood.level = rowAt(4);
    rideDecks(game);
    expect([raft.y, hero.y, laid.y]).toEqual([172, 172, 184]);
  });

  it('catches a body about to land on it as it comes up', () => {
    const { game, flood, hero, raft } = raftGame();
    Object.assign(hero, { y: 183, airborne: true });
    flood.level = rowAt(4);
    rideDecks(game);
    expect(hero.y).toBe(raft.y);
  });

  it('goes under a while after it is stood on, and comes up again once let go', () => {
    const { game, flood, hero, raft } = raftGame();
    ride(game, 18);
    expect(raft.y).toBe(184);

    ride(game, 60);
    expect(raft.y).toBeGreaterThan(flood.level);
    expect(hero.y).toBe(raft.y);

    hero.x = 100;
    ride(game, 200);
    expect(raft.y).toBe(184);
  });

  it('leaves every other deck alone', () => {
    const ledge = { x: 0, y: 100, width: 32, kind: 'tile' };
    expect(floatingDecks([ledge])[0]).toBe(ledge);
  });
});
