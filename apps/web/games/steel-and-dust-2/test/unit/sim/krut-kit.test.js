import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { KRUT_KIT } from '../../../src/data/enemies/boss-kits/krut.js';
import { bossTurned, thinkKitBoss } from '../../../src/sim/brains/enemy/boss-kit.js';
import { oweSkill } from '../../../src/sim/brains/enemy/kit-turns.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { hasOpened, krutArena } from '../../support/krut-arena.js';
import { closeCourt, openCourt } from '../../support/krut-court.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

function think({ game, krut }, share = 1) {
  krut.ai.cooldown = 0;
  krut.hp = krut.maxHp * share;
  thinkKitBoss(game, krut, { kit: KRUT_KIT, distance: Math.abs(krut.x - game.player.x) });

  return krut.move?.id;
}

describe("Krut's kit", () => {
  beforeEach(() => {
    Math.random = () => 0;
  });
  afterEach(() => {
    Math.random = originalRandom;
    closeCourt();
  });

  it('comes in on the wing and goes to his perch before he fights', () => {
    const game = createPlayingGame();
    game.arena = { left: 0, right: 384 };
    spawnEnemy(game, 'krut', 1);
    const krut = game.boss;
    expect(krut.y).toBeLessThan(game.player.y - 30);
    for (let i = 0; i < 200 && !krut.move; i++) {
      runTicks(game, 1);
      expect(krut.y).toBeLessThan(game.player.y - 10);
    }

    expect(krut.move.id).toBe('krutArrive');
  });

  it('swoops from afar, and beats a wing at a hero under him', () => {
    expect(think(krutArena({ hero: 120, at: 260 }))).toBe('krutSwoop');

    const near = krutArena({ hero: 200, at: 220 });
    Math.random = () => 0.5;
    expect(think(near)).toBe('krutBuffet');
  });

  it('never beats his wing twice running, and follows it and his knee with a skill', () => {
    Math.random = () => 0.5;
    const arena = krutArena({ hero: 200, at: 220 });
    expect(think(arena)).toBe('krutBuffet');
    expect(KRUT_KIT.opensWith).toContain(think(arena));

    const knelt = krutArena({ hero: 200, at: 220 });
    oweSkill(knelt.krut);
    expect(KRUT_KIT.opensWith).toContain(think(knelt));
  });

  it('shows the swoop, the gale and the feathers before the dust, worn down to half', () => {
    Math.random = () => 0.5;
    const arena = krutArena({ hero: 200, at: 220 });
    const shown = [0.45, 0.45, 0.45].map((share) => think(arena, share));
    expect(new Set(shown)).toEqual(new Set(KRUT_KIT.opensWith));
    expect(bossTurned(arena.krut)).toBe(true);
    expect(think(arena, 0.45)).toBe('krutIntoStorm');
  });

  it('flies out of the dust before he strikes, a hero right under him or not', () => {
    Math.random = () => 0.5;
    const court = openCourt();
    const arena = krutArena({ court, hero: 350, at: 340 });
    hasOpened(arena.krut);
    arena.krut.ai.kit.opened = true;
    arena.krut.ai.kit.ultReadyAt = Infinity;
    arena.game.storm = { left: 64, right: 84 };
    expect(think(arena, 0.48)).toBeUndefined();

    arena.krut.ai.cooldown = 9999;
    for (let i = 0; i < 240; i++) {
      arena.game.player.x = arena.left + 350;
      thinkKitBoss(arena.game, arena.krut, { kit: KRUT_KIT, distance: 20 });
      arena.krut.x += arena.krut.vx;
    }

    expect(arena.krut.x).toBeLessThan(arena.left + 384 - 84 - 30);
  });

  it('opens his second half from the storm, and swoops out of it from then on', () => {
    const arena = krutArena({ hero: 120, at: 260 });
    hasOpened(arena.krut);
    expect(think(arena, 0.48)).toBe('krutIntoStorm');
    Object.assign(arena.krut, { move: null, state: 'idle' });
    expect(think(arena, 0.48)).not.toBe('krutIntoStorm');
    Object.assign(arena.krut, { move: null, state: 'idle' });
    expect(think(arena, 0.48)).toBe('krutIntoStorm');
  });

  it('keeps his ultimate for his own road and below 40%', () => {
    const court = openCourt();
    const own = krutArena({ court });
    hasOpened(own.krut);
    own.krut.ai.kit.opened = true;
    expect(think(own, 0.38)).toBe('krutTempest');

    const other = krutArena();
    hasOpened(other.krut);
    other.krut.ai.kit.opened = true;
    expect(think(other, 0.38)).not.toBe('krutTempest');
  });
});
