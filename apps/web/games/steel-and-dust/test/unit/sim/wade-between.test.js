import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { runTicks } from '../../support/test-game.js';
import { playMove, yeakGame } from '../../support/yeak-game.js';

const { churning } = ENEMY_MOVES;
const [FIRST, SECOND] = churning.clubLands.at;

function churn({ hero, at = 200, ticks }) {
  const { game, boss } = yeakGame({ at, hero });
  game.player.invincible = 99999;
  playMove(game, boss, 'churning', 1);
  for (let i = 1; i < ticks; i++) {
    game.player.x = hero;
    runTicks(game, 1);
  }

  return { game, boss };
}

describe('the Churning of the Flood', () => {
  it('stands for its first blow, then wades for the hero before the next', () => {
    expect(churn({ hero: 40, ticks: FIRST }).boss.x).toBe(200);

    const { boss } = churn({ hero: 40, ticks: SECOND });
    expect(boss.x).toBeLessThan(180);
    expect(boss.x).toBeGreaterThan(160);
  });

  it('stands still for a while before each blow lands, so it is seen where it will fall', () => {
    const last = Math.max(...churning.wadesBetween.during.map(([, until]) => until));

    expect(churning.clubLands.at.at(-1) - last).toBeGreaterThanOrEqual(8);
    churning.wadesBetween.during.forEach(([, until], i) => {
      expect(churning.clubLands.at[i + 1] - until).toBeGreaterThanOrEqual(8);
      expect(churning.clubLands.at[i + 1] - churning.wadesBetween.turnsAt[i]).toBeGreaterThan(24);
    });
  });

  it('does not walk over a hero who is under his club already', () => {
    expect(churn({ hero: 150, ticks: SECOND }).boss.x).toBe(200);
  });

  it('comes round on a hero who got behind him', () => {
    const { game, boss } = churn({ hero: 120, ticks: FIRST });
    expect(boss.facing).toBe(-1);

    game.player.x = 300;
    for (let i = 0; i < SECOND - FIRST; i++) {
      game.player.x = 300;
      runTicks(game, 1);
    }

    expect(boss.facing).toBe(1);
  });
});
