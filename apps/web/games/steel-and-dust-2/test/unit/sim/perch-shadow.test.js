import { describe, expect, it } from 'vitest';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { castShadow, followHeroBelow } from '../../../src/sim/hazards/perch-shadow.js';
import { standOff } from '../../support/lion-terrace.js';

function shadowOfThePerched() {
  const { game, twin } = standOff();
  startMove(game, twin, 'lionPerch');
  castShadow(game, twin);

  return { game, twin, shadow: game.projectiles.at(-1) };
}

describe('the shadow of a lion waiting overhead', () => {
  it('starts under the hero and follows him slower than he runs', () => {
    const { game, shadow } = shadowOfThePerched();
    const from = game.player.x;

    expect(shadow).toMatchObject({ kind: 'perchShadow', x: from });

    game.player.x += 60;
    for (let i = 0; i < 20; i++) {
      followHeroBelow(game, shadow);
    }

    expect(shadow.x).toBeGreaterThan(from + 20);
    expect(shadow.x).toBeLessThan(game.player.x);
  });

  it('is gone once the lion lets itself drop', () => {
    const { game, twin, shadow } = shadowOfThePerched();
    followHeroBelow(game, shadow);

    expect(shadow.dead).toBeFalsy();

    startMove(game, twin, 'lionDrop');
    followHeroBelow(game, shadow);

    expect(shadow.dead).toBe(true);
  });
});
