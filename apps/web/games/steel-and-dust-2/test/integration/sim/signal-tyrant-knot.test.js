import { describe, expect, it } from 'vitest';
import { deflectShots } from '../../../src/sim/combat/deflect-shots.js';
import { hangKnot, knotBox } from '../../../src/sim/hazards/signal-tyrant-knot.js';
import { duelWithSignalTyrant } from '../../support/signal-tyrant-duel.js';

describe('the bright knot in his threads', () => {
  it('snaps once, though the same blow passes through it on its next tick too', () => {
    const game = duelWithSignalTyrant();
    const { boss, player } = game;
    game.projectiles = [];
    const knot = hangKnot(game, { x: player.x, y: player.y - 20, boss });
    const { hp } = boss;

    deflectShots(game, player, knotBox(knot));
    const left = boss.hp;
    deflectShots(game, player, knotBox(knot));

    expect(left).toBeLessThan(hp);
    expect(boss.hp).toBe(left);
  });
});
