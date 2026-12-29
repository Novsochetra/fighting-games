import { describe, expect, it } from 'vitest';
import { LEAP_SHEET } from '../../../../src/data/enemies/neak-pean-sheets.js';
import { lookOf } from '../../../../src/render/fighters/enemy-fighter.js';
import { spawnEnemy } from '../../../../src/sim/stage/spawn-enemy.js';
import { createTestGame } from '../../../support/test-game.js';

const SHEETS = { images: { [LEAP_SHEET]: {} }, ready: { [LEAP_SHEET]: true } };

function waiting(kind) {
  const game = createTestGame();
  spawnEnemy(game, kind, 1);
  const raider = game.fighters.at(-1);

  return Object.assign(raider, { state: 'idle', leap: { strip: `${kind}Wait`, frame: 2 } });
}

describe('a raider who waits on a ledge for a hoist', () => {
  it('is drawn from the sheet of leaps where he is painted on it', () => {
    expect(lookOf(SHEETS, waiting('diver'))).toEqual({ id: LEAP_SHEET, frame: ['diverWait', 2] });
  });

  it('stands as he does on the road where he is not', () => {
    const { id, frame } = lookOf(SHEETS, waiting('hanger'));

    expect(id).toBe('hanger');
    expect(frame[0]).toBe('idle');
  });
});
