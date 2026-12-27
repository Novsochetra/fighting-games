import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { FEATHER, throwFeathers } from '../../../src/sim/hazards/krut-feathers.js';
import { isFeather, sendBack } from '../../../src/sim/hazards/krut-feather-back.js';
import { isDeflectable } from '../../../src/sim/hazards/shot-rules.js';
import { krutArena } from '../../support/krut-arena.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const kindOf = (game, kind) => game.projectiles.filter((shot) => shot.kind === kind);

function thrown(options) {
  const arena = krutArena(options);
  arena.game.player.invincible = 9999;
  throwFeathers(arena.game, arena.krut);

  return arena;
}

describe('his feathers', () => {
  beforeEach(() => {
    Math.random = () => 0.5;
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('come down as three round the hero and stand there', () => {
    const { game } = thrown();
    const { x } = game.player;
    expect(kindOf(game, 'krutFeather')).toHaveLength(3);
    runTicks(game, 60);
    const spots = kindOf(game, 'krutFeatherStuck').map((shot) => Math.round(shot.x - x));
    expect(spots.sort((first, second) => first - second)).toEqual([
      expect.closeTo(-46, -1),
      expect.closeTo(0, -1),
      expect.closeTo(46, -1),
    ]);
  });

  it('leave a hero on the side they came down on, and never pull one back through', () => {
    const { game } = thrown();
    runTicks(game, 60);
    const [feather] = kindOf(game, 'krutFeatherStuck');
    Object.assign(game.player, { x: feather.x + 3, state: 'walk', vx: 1.5, airborne: false });
    runTicks(game, 1);
    expect(game.player.x).toBeGreaterThan(feather.x);
  });

  it('strike a hero once between the three of them', () => {
    const { game } = krutArena();
    throwFeathers(game, game.boss);
    runTicks(game, 60);
    expect(game.player.maxHp - game.player.hp).toBe(FEATHER.damage);
  });

  it('never stand thicker than a few, and let go in time', () => {
    const { game, krut } = thrown();
    for (let i = 0; i < 3; i++) {
      runTicks(game, 50);
      throwFeathers(game, krut);
    }

    runTicks(game, 50 + FEATHER.fades);
    expect(kindOf(game, 'krutFeatherStuck').length).toBeLessThanOrEqual(FEATHER.most);
    runTicks(game, FEATHER.stands + 60);
    expect(kindOf(game, 'krutFeatherStuck')).toEqual([]);
  });

  it('come apart into small ones that fall behind the fighters, and hide none of them', () => {
    const { game } = thrown();
    runTicks(game, 60);
    runTicks(game, FEATHER.stands);
    const small = game.summons.filter(({ sprite }) => sprite?.startsWith('krutPlumes'));
    expect(small).toHaveLength(3);
    expect(small.every(({ behind }) => behind)).toBe(true);
  });

  it('can be struck in the air or standing, and fly at him once they are', () => {
    const { game, krut } = thrown();
    const [flying] = game.projectiles;
    expect(isDeflectable(flying)).toBe(true);
    sendBack(game, flying, game.player);
    expect([flying.kind, flying.side, isFeather(flying)]).toEqual([
      'krutFeatherBack',
      'player',
      false,
    ]);

    const { hp } = krut;
    runTicks(game, 60);
    expect(krut.hp).toBe(hp - 16);
  });

  it('fly on past him where he is up out of sight', () => {
    const { game, krut } = thrown();
    Object.assign(krut, {
      state: 'attack',
      move: { startup: 400, active: 1, recovery: 1, vanish: [0, 400], asStone: [0, 400] },
      moveTime: 0,
    });
    sendBack(game, game.projectiles[0], game.player);
    runTicks(game, 80);
    expect(krut.hp).toBe(krut.maxHp);
  });
});
