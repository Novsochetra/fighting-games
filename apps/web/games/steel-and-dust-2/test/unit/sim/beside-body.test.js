import { describe, expect, it } from 'vitest';
import { besideBody } from '../../../src/sim/combat/beside-body.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { showDamageNumber } from '../../../src/sim/combat/hit-feedback.js';
import { PLACE, itIsUp } from '../../support/false-naga-game.js';

const CLEAR_OF_IT = 50;

describe('what is written of the last blow at a giant', () => {
  it('stands on the side of it that has more room on the screen', () => {
    const game = { camera: { x: 1000 } };

    expect(besideBody(game, { x: 1100 })).toBeGreaterThan(1100);
    expect(besideBody(game, { x: 1300 })).toBeLessThan(1300);
  });

  it.each(['left', 'middle', 'right'])('is clear of the False Naga at its %s place', (at) => {
    const { game, boss } = itIsUp({ at });
    game.floaters = [];
    boss.hp = 0;
    const blow = { attacker: game.player, target: boss, x: boss.x, y: boss.y - 30 };
    showDamageNumber(game, blow, { direction: 1, damage: 12 });
    knockOut(game, boss, 1);

    expect(game.floaters.map(({ text }) => text)).toEqual(['12', '+5000']);
    for (const { x } of game.floaters) {
      expect(Math.abs(x - PLACE[at])).toBeGreaterThan(CLEAR_OF_IT);
    }
  });

  it('stays over any other raider', () => {
    const { game } = itIsUp();
    const raider = { ...game.boss, def: { ...game.boss.def, inPools: false, boss: false } };
    game.floaters = [];
    knockOut(game, raider, 1);

    expect(game.floaters.at(-1).x).toBe(raider.x);
  });
});
