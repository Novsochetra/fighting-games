import { describe, expect, it } from 'vitest';
import { applyHit } from '../../../src/sim/combat/apply-hit.js';
import { isHovering } from '../../../src/sim/fighters/hover.js';
import { krutArena } from '../../support/krut-arena.js';
import { runTicks } from '../../support/test-game.js';

const blow = (damage, more = {}) => ({
  damage,
  knockback: [1, 0],
  hitstop: 2,
  hitstun: 10,
  ...more,
});

function struck(move) {
  const { game, krut } = krutArena();
  runTicks(game, 60);
  const { x, y } = krut;
  applyHit(game, { attacker: game.player, target: krut, move, x, y: y - 40 });

  return { game, krut };
}

describe('a flier', () => {
  it('eases to the row he holds and stays off the floor, on his feet as far as armor goes', () => {
    const { game, krut } = krutArena();
    const floor = game.player.y;
    const rows = [];
    for (let i = 0; i < 300; i++) {
      runTicks(game, 1);
      krut.ai.cooldown = 9999;
      rows.push(krut.y);
    }

    expect(Math.max(...rows)).toBeLessThan(floor - 20);
    expect(krut.airborne).toBe(false);
    expect(rows.every((row, i) => i === 0 || Math.abs(row - rows[i - 1]) <= 3)).toBe(true);
  });

  it('shrugs off a light blow and is brought down on a knee by a heavy one', () => {
    const light = struck(blow(8));
    expect([light.krut.state, isHovering(light.krut)]).toEqual(['walk', true]);

    const heavy = struck(blow(14));
    expect(isHovering(heavy.krut)).toBe(false);
    runTicks(heavy.game, 30);
    expect(heavy.krut.move.id).toBe('krutKneel');
    expect(heavy.krut.y).toBe(heavy.game.player.y);
  });

  it('is not shoved by the hero under him, nor shoves them', () => {
    const { game, krut } = krutArena({ hero: 200, at: 200 });
    game.player.x = krut.x;
    const { x } = game.player;
    runTicks(game, 10);
    expect(game.player.x).toBe(x);
  });
});
