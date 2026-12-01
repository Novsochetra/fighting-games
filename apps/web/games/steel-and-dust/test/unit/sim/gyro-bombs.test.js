import { describe, expect, it } from 'vitest';
import { BOAT_DECK_Y, LAKE } from '../../../src/data/boats.js';
import { BOMB } from '../../../src/data/lake-hazards.js';
import { launchGyro } from '../../../src/sim/hazards/gyro.js';
import { batBomb, dropBomb, updateBombs } from '../../../src/sim/hazards/gyro-bombs.js';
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
    dropBomb(game, { x: raider.x, y: 80 });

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
