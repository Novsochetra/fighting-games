import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../src/config.js';
import { GYRO } from '../../../src/data/lake-hazards.js';
import { strikeGyro } from '../../../src/sim/hazards/gyro-down.js';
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

  it('comes in low on every second pass, in reach of a jumping blow', () => {
    const { game } = createChaseGame();
    const heights = [];
    for (let i = 0; i < 4; i++) {
      launchGyro(game);
      heights.push(game.lakeRaid.gyro.y);
      game.lakeRaid.gyro = null;
    }

    expect(heights).toEqual([GYRO.y, GYRO.lowY, GYRO.y, GYRO.lowY]);
  });

  it('carries one bomb more from its third pass on', () => {
    const { game } = createChaseGame();
    const bombs = [];
    for (let i = 0; i < 4; i++) {
      launchGyro(game);
      bombs.push(game.lakeRaid.gyro.bombs);
      game.lakeRaid.gyro = null;
    }

    expect(bombs).toEqual([GYRO.bombs, GYRO.bombs, GYRO.laterBombs, GYRO.laterBombs]);
  });

  it('is knocked about by one blow, smoking after it, and comes down at the second', () => {
    const { game } = createChaseGame();
    launchGyro(game);
    const gyro = game.lakeRaid.gyro;

    strikeGyro(game, gyro);
    expect(gyro.state).toBe('flying');
    expect(gyro.hits).toBe(1);
    strikeGyro(game, gyro);
    expect(gyro.hits).toBe(1);
    const particles = game.particles.length;
    gyro.time = GYRO.smokeEvery - 1;
    updateGyro(game);
    expect(game.particles.length).toBeGreaterThan(particles);

    gyro.cooldown = 0;
    strikeGyro(game, gyro);
    expect(gyro.state).toBe('downed');
    expect(game.score).toBe(GYRO.downBonus);
  });
});
