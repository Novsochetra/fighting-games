import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, LAKE } from '../../../src/data/boats.js';
import { BOMB } from '../../../src/data/lake-hazards.js';
import { updateBlasts } from '../../../src/sim/hazards/bomb-blast.js';
import { launchGyro } from '../../../src/sim/hazards/gyro.js';
import { batBomb, climbTicks, dropBomb, updateBombs } from '../../../src/sim/hazards/gyro-bombs.js';
import { createChaseGame, raiderOn } from '../../support/lake-game.js';

function fall(game, ticks = 200) {
  for (let i = 0; i < ticks && game.lakeRaid.bombs.length; i++) {
    updateBombs(game);
  }
}

describe("the gyrocopter's bomb", () => {
  it('blows up on the deck it falls on, throwing the hero down and leaving it burning', () => {
    const { game, sounds, deck } = createChaseGame();
    const hp = game.player.hp;
    dropBomb(game, { x: game.player.x, y: 80 });

    fall(game);
    expect(game.lakeRaid.blasts).toHaveLength(1);
    expect(game.lakeRaid.blasts[0].y).toBe(BOAT_DECK_Y);
    expect(game.player.hp).toBeLessThan(hp);
    expect(game.lakeRaid.fires[0].deck).toBe(deck);
    expect(sounds).toContain('boom');
  });

  it('throws the raiders it catches overboard', () => {
    const { game, deck } = createChaseGame();
    const raider = raiderOn(game, 'grunt', { x: deck.x + 90, y: deck.y });
    // the boats stand still here, and a bomb drifts on with the convoy as it falls
    dropBomb(game, { x: raider.x, y: 150 });

    fall(game);
    expect(raider.state).toBe('ko');
    expect(raider.y).toBe(LAKE.level);
    expect(game.score).toBeGreaterThanOrEqual(BOMB.raiderBonus);
  });

  it('falls harmlessly into the water between the boats, in rings', () => {
    const { game, sounds, deck } = createChaseGame();
    dropBomb(game, { x: deck.x - 14, y: 176 });

    fall(game);
    expect(game.lakeRaid.blasts).toEqual([]);
    expect(game.lakeRaid.rings).toHaveLength(1);
    expect(game.lakeRaid.rings[0].y).toBe(LAKE.level);
    expect(sounds).toContain('splash');
  });

  it('throws up a spout of water where it falls in, which falls back and is gone', () => {
    const { game, deck } = createChaseGame();
    dropBomb(game, { x: deck.x - 14, y: 176 });

    fall(game);
    expect(game.lakeRaid.spouts).toEqual([
      expect.objectContaining({ x: game.lakeRaid.rings[0].x, time: 0 }),
    ]);

    for (let i = 0; i < 60; i++) {
      updateBlasts(game);
    }

    expect(game.lakeRaid.spouts).toEqual([]);
  });

  it('hit back, flies up into the gyrocopter and brings it down', () => {
    const { game } = createChaseGame();
    launchGyro(game);
    const gyro = game.lakeRaid.gyro;
    gyro.x = game.player.x + 20;
    dropBomb(game, { x: game.player.x + 10, y: 140 });
    const [bomb] = game.lakeRaid.bombs;

    batBomb(game, bomb, 1);
    expect(bomb.batted).toBe(true);
    expect(bomb.vy).toBeLessThan(0);
    const hp = game.player.hp;
    for (let i = 0; i < 60 && game.lakeRaid.bombs.length; i++) {
      gyro.x += gyro.direction * 1.3 + 0.5;
      updateBombs(game);
    }

    expect(gyro.state).toBe('downed');
    expect(game.player.hp).toBe(hp);
  });
});

describe('the climb of a bomb hit back', () => {
  const [, rise] = BOMB.batSpeed;
  const gravity = BOMB.gravity * 0.2;

  // a batted bomb's own steps: it rises by its speed, and its light gravity slows it
  function stepsToClimb(height) {
    let y = 0;
    let vy = rise;
    let ticks = 0;
    while (-y < height && vy < 0) {
      y += vy;
      vy += gravity;
      ticks++;
    }

    return ticks;
  }

  it('takes no time to climb nothing', () => {
    expect(climbTicks(0, rise)).toBe(0);
  });

  it('reaches a height in the ticks the bomb itself takes, within one', () => {
    for (const height of [20, 60, 100, 140]) {
      expect(Math.abs(climbTicks(height, rise) - stepsToClimb(height)), `${height}`).toBeLessThan(
        1,
      );
    }
  });

  it('gives the tick the climb stops for a height out of reach', () => {
    expect(climbTicks(10000, rise)).toBeCloseTo(-rise / gravity);
  });
});
