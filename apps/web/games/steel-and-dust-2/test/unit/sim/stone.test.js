import { describe, expect, it } from 'vitest';
import { isStone } from '../../../src/sim/bosses/stone.js';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { freezeTarget } from '../../../src/sim/combat/freeze.js';
import { autoFace } from '../../../src/sim/fighters/aim.js';
import { reviveHero } from '../../../src/sim/stage/revive.js';
import { ultTargets } from '../../../src/sim/ultimates/common.js';
import { krutArena } from '../../support/krut-arena.js';

const BLOW = { damage: 30, knockback: [2, -4], launch: true, hitstop: 4, hitstun: 20 };

// a boss in the middle of a move that turns him to stone, there to be struck or gone out of reach
function stoneBoss({ gone = false } = {}) {
  const sounds = [];
  const arena = krutArena({ hero: 200, at: 240, io: { sfx: (key) => sounds.push(key) } });
  const move = { id: 'stone', startup: 50, active: 1, recovery: 1, asStone: [10, 40] };
  Object.assign(arena.krut, {
    state: 'attack',
    move: gone ? { ...move, vanish: [10, 40] } : move,
    moveTime: 20,
  });

  return { ...arena, sounds };
}

const strike = (game, target) =>
  applyHit(game, { attacker: game.player, target, move: BLOW, x: target.x, y: target.y - 20 });

describe('a boss who is stone', () => {
  it('is so only between the ticks his move names', () => {
    const { krut } = stoneBoss();
    expect(isStone(krut)).toBe(true);
    krut.moveTime = 40;
    expect(isStone(krut)).toBe(false);
  });

  it('takes no harm from a blow, which rings off him', () => {
    const { game, krut, sounds } = stoneBoss();
    const { hp } = krut;
    expect(strike(game, krut)).toBe(true);
    expect(krut.hp).toBe(hp);
    expect(sounds).toContain('armor');
  });

  it('is called stone, but for a living one, whose feathers only flash', () => {
    const { game, krut } = stoneBoss();
    strike(game, krut);
    expect(game.floaters).toEqual([]);
    expect(krut.armorFlash).toBeGreaterThan(0);

    Object.assign(krut, { blockFlash: 0, def: { ...krut.def, glances: false } });
    strike(game, krut);
    expect(game.floaters.map(({ text }) => text)).toEqual(['stone']);
  });

  it('gives a blow nothing to ring off where he has gone out of reach', () => {
    const { game, krut, sounds } = stoneBoss({ gone: true });
    sounds.length = 0;
    expect(strike(game, krut)).toBe(false);
    expect([krut.hp, sounds]).toEqual([krut.maxHp, []]);
  });

  it('is found by no ultimate, ice, aim or reviving hero', () => {
    const { game, krut } = stoneBoss();
    freezeTarget(game, krut, { duration: 60 });
    expect(krut.frozen).toBeUndefined();
    expect(ultTargets(game)).toEqual([]);

    game.settings.aim = true;
    game.player.facing = -1;
    autoFace(game, game.player);
    expect(game.player.facing).toBe(-1);

    reviveHero(game, game.player);
    expect(krut.state).toBe('attack');
  });
});
