import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../../src/data/enemies/enemy-sprites.js';
import { DRUM, YIELDING } from '../../../../src/data/wall-soldiers.js';
import { enemyAnimation } from '../../../../src/sim/enemy-animation.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { runTicks } from '../../../support/test-game.js';
import { createWallGame } from '../../../support/wall-game.js';

const SPRITE = ENEMY_SPRITES.stonespear;
const { frames } = SPRITE.strips.walk;

describe("a stone soldier's heavy walk", () => {
  it('takes its frame from the way he has gone, so his feet never slide', () => {
    const { game } = createWallGame();
    const { x, y } = game.player;
    const soldier = spawnRaiderAt(game, 'stonespear', { x: x + 190, y });
    // at a drum's pace no tick of these ends right between two frames
    soldier.quickened = DRUM.quick;
    const start = soldier.x;
    const shown = [];
    const byTheWay = [];
    for (let i = 0; i < 60; i++) {
      runTicks(game, 1);
      const round = ((start - soldier.x) % SPRITE.stride) / SPRITE.stride;
      shown.push(enemyAnimation(soldier, SPRITE));
      byTheWay.push(['walk', Math.floor(round * frames)]);
    }

    expect(start - soldier.x).toBeGreaterThan(SPRITE.stride);
    expect(shown).toEqual(byTheWay);
  });
});

describe('a stone soldier on his way home', () => {
  it('is shown on the frames of that way, not on those of his fall', () => {
    const goingHome = { parts: YIELDING, time: 30 };

    expect(enemyAnimation({ state: 'ko', goingHome, def: {} }, SPRITE)[0]).toBe('kneel');
  });
});
