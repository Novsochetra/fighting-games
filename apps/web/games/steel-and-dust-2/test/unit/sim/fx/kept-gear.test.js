import { describe, expect, it } from 'vitest';
import { GEAR_PIECES } from '../../../../src/data/gear-pieces.js';
import { knockOut } from '../../../../src/sim/combat/knock-out.js';
import { letGo } from '../../../../src/sim/fx/kept-gear.js';
import { updateEffects } from '../../../../src/sim/fx/update-effects.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../../support/test-game.js';

const gearOf = ({ effects }) =>
  effects.filter(({ kind, time, duration }) => kind === 'gear' && time < duration);

function knockedUp() {
  const game = createPlayingGame();
  const prow = spawnRaiderAt(game, 'prow', { x: game.player.x + 40, y: game.player.y });
  Object.assign(prow, { state: 'juggle', airborne: true, vy: -4, facing: -1 });
  letGo(game, { bearer: prow, direction: 1 });
  const step = (ticks) => {
    for (let tick = 0; tick < ticks; tick++) {
      updateEffects(game);
    }
  };

  return { game, prow, step };
}

describe('what a Prow Bearer lets go of as he is knocked down alive', () => {
  it('flies by itself and lies beside him, where he will take it up again', () => {
    const { game, prow, step } = knockedUp();
    prow.x += 30;
    prow.state = 'down';
    step(80);

    expect(gearOf(game).map(({ piece, x, y }) => [piece, x, y])).toEqual(
      ['loose', 'oar'].map((piece) => [piece, prow.x - GEAR_PIECES[piece].lies, prow.y]),
    );
  });

  it('swings out clear ahead of him and is down when he is', () => {
    const { game, prow, step } = knockedUp();
    const ahead = () => gearOf(game).map(({ x }) => (x - prow.x) * prow.facing);
    const before = ahead();
    step(8);

    ahead().forEach((now, index) => expect(now).toBeGreaterThan(before[index] + 10));
    step(24);
    expect(gearOf(game).every(({ landed }) => landed)).toBe(true);
  });

  it('is in his hands again as he gets up', () => {
    const { game, prow, step } = knockedUp();
    prow.state = 'getup';
    step(2);

    expect(gearOf(game)).toEqual([]);
  });

  it('goes up with him when he is struck again, and never twice', () => {
    const { game, prow, step } = knockedUp();
    step(40);
    prow.vy = -4;
    letGo(game, { bearer: prow, direction: 1 });

    expect(gearOf(game)).toHaveLength(2);
    expect(gearOf(game).every(({ landed, vy }) => !landed && vy < 0)).toBe(true);
  });

  it('is left to lie once he is beaten for good', () => {
    const { game, prow, step } = knockedUp();
    step(10);
    knockOut(game, prow, 1);
    step(90);

    expect(gearOf(game).map(({ piece }) => piece)).toEqual(['loose', 'oar']);
    expect(gearOf(game).every(({ by }) => !by)).toBe(true);
  });
});
