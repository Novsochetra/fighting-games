import { describe, expect, it } from 'vitest';
import { BREAKABLE, BREAKABLE_KINDS } from '../../../src/data/lake-hazards.js';
import { breakableBox } from '../../../src/sim/combat/boxes.js';
import {
  createBreakables,
  strikeBreakable,
  updateBreakables,
} from '../../../src/sim/hazards/breakables.js';
import { createLootGame, soundKeys } from '../../support/loot-game.js';

function marketGame(kind) {
  const { game, sounds } = createLootGame();
  game.breakables = createBreakables([{ x: 200, y: game.player.y, kind }]);

  return { game, sounds, thing: game.breakables[0] };
}

describe('a breakable in the market', () => {
  it('smashes at one blow, spilling what was in it and scoring', () => {
    const { game, sounds, thing } = marketGame('jar');

    strikeBreakable(game, thing);

    expect(thing.broken).toBe(true);
    expect(game.loot.map((piece) => piece.kind)).toEqual(BREAKABLE_KINDS.jar.loot);
    expect(game.score).toBe(BREAKABLE.score);
    expect(soundKeys(sounds)).toContain('break');
  });

  it.each(Object.keys(BREAKABLE_KINDS))(
    'breaks up, if it is a %s, into shards of its own',
    (kind) => {
      const { game, thing } = marketGame(kind);
      thing.hits = BREAKABLE_KINDS[kind].hits - 1;

      strikeBreakable(game, thing);

      const shards = game.particles.filter((particle) => particle.kind === 'chunk');
      expect(thing.broken).toBe(true);
      expect(new Set(shards.map(({ color }) => color)).size).toBe(2);
    },
  );

  it('takes a barrel two blows, the first only knocking it', () => {
    const { game, sounds, thing } = marketGame('barrel');

    strikeBreakable(game, thing);
    expect(thing.broken).toBe(false);
    expect(thing.shake).toBeGreaterThan(0);
    expect(soundKeys(sounds)).toEqual(['blunt']);

    for (let i = 0; i < BREAKABLE.cooldown; i++) {
      updateBreakables(game);
    }

    strikeBreakable(game, thing);
    expect(thing.broken).toBe(true);
  });

  it('counts a second blow only once the first has passed', () => {
    const { game, thing } = marketGame('barrel');

    strikeBreakable(game, thing);
    strikeBreakable(game, thing);

    expect(thing.hits).toBe(1);
  });

  it('stands its box on the floor, as wide as it is drawn', () => {
    const box = breakableBox({ x: 100, y: 184, kind: 'crate' });

    expect(box).toEqual({ x: 85, y: 160, width: 30, height: 24 });
  });

  it('breaks a second kind of crate as it breaks the first', () => {
    const { game, thing } = marketGame('openCrate');

    strikeBreakable(game, thing);

    const { frame, hits, loot } = BREAKABLE_KINDS.openCrate;
    expect(thing.broken).toBe(true);
    expect(game.loot.map((piece) => piece.kind)).toEqual(loot);
    expect({ hits, loot }).toEqual({
      hits: BREAKABLE_KINDS.crate.hits,
      loot: BREAKABLE_KINDS.crate.loot,
    });
    expect(frame).not.toBe(BREAKABLE_KINDS.crate.frame);
  });

  it('is never struck again once broken', () => {
    const { game, thing } = marketGame('crate');
    strikeBreakable(game, thing);
    const loot = game.loot.length;

    for (let i = 0; i < 20; i++) {
      updateBreakables(game);
    }

    strikeBreakable(game, thing);
    expect(game.loot.length).toBe(loot);
  });
});
