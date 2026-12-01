import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { GYRO } from '../../../src/data/lake-hazards.js';
import { launchGyro, updateGyro } from '../../../src/sim/hazards/gyro.js';
import { createChaseGame } from '../../support/lake-game.js';

function flyPast(game) {
  const dropped = [];
  for (let i = 0; i < 2000 && game.lakeRaid.gyro; i++) {
    updateGyro(game);
    dropped.push(...game.lakeRaid.bombs.splice(0));
  }

  return dropped;
}

describe('the gyrocopter', () => {
  it('comes in from one side of the screen, then the other', () => {
    const { game } = createChaseGame();

    launchGyro(game);
    expect(game.lakeRaid.gyro.direction).toBe(1);
    expect(game.lakeRaid.gyro.x).toBeLessThan(game.camera.x);
    game.lakeRaid.gyro = null;
    launchGyro(game);
    expect(game.lakeRaid.gyro.direction).toBe(-1);
    expect(game.lakeRaid.gyro.x).toBeGreaterThan(game.camera.x + VIEW_WIDTH);
  });

  it('flies clear of the HUD along the top', () => {
    expect(GYRO.y - 31).toBeGreaterThanOrEqual(36);
  });

  it('drops its bombs one after another over the decks, and flies off', () => {
    const { game } = createChaseGame();
    launchGyro(game);
    const bombs = flyPast(game);

    expect(bombs).toHaveLength(GYRO.bombs);
    for (const bomb of bombs) {
      expect(bomb.x).toBeGreaterThan(game.camera.x + GYRO.inset - 40);
    }

    expect(game.lakeRaid.gyro).toBe(null);
  });
});
