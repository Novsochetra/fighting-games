import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { hangColumns } from '../../../src/sim/hazards/gravity-warden-stones.js';
import { throwSun } from '../../../src/sim/hazards/gravity-warden-sun.js';
import { releaseWave } from '../../../src/sim/hazards/gravity-warden-wave.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { court, duelWithGravityWarden } from '../../support/gravity-warden-duel.js';
import { stand } from '../../support/ride-game.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const at = (offset) => court.left + offset;

// the boss hangs far off and does nothing, the hero stands out of the way
function quietCourt(offset = 30) {
  const game = duelWithGravityWarden();
  startMove(game, game.boss, 'wardenBurntOut');
  stand(game, game.player, at(offset));
  game.player.invincible = 0;

  return game;
}

const lostBy = ({ player }) => player.maxHp - player.hp;

describe('what the Gravity Warden sends along the floor and through the air', () => {
  beforeEach(() => {
    Math.random = seededRandom(3);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it('a wave keeps to the floor down the steps, and dies down', () => {
    const game = quietCourt();
    releaseWave(game, { x: at(100), y: groundAt(game.terrain, at(100)), direction: 1 });
    const [wave] = game.projectiles;
    for (let i = 0; i < 60; i++) {
      runTicks(game, 1);
      expect(wave.y).toBe(groundAt(game.terrain, wave.x));
    }

    expect(wave.x).toBeGreaterThan(at(170));
    runTicks(game, 60);
    expect(game.projectiles).toHaveLength(0);
    expect(lostBy(game)).toBe(0);
  });

  it('a wave strikes who stands in its way once', () => {
    const game = quietCourt(100);
    releaseWave(game, { x: at(60), y: groundAt(game.terrain, at(60)), direction: 1 });
    runTicks(game, 60);
    expect(lostBy(game)).toBe(8);
  });

  it('a column of stones hangs, then falls on its spot and nowhere else', () => {
    for (const [offset, hurts] of [
      [60, true],
      [92, false],
    ]) {
      const game = quietCourt(offset);
      hangColumns(game, { spots: [at(60)], falls: 40 });
      runTicks(game, 38);
      expect(lostBy(game)).toBe(0);
      expect(game.projectiles.every(({ y, floor }) => floor - y > 50)).toBe(true);
      runTicks(game, 50);
      expect(lostBy(game) > 0, `standing at ${offset}`).toBe(hurts);
      expect(game.projectiles).toHaveLength(0);
    }
  });

  it('the ball can be reached with a blow for a third of a second and more before it bursts', () => {
    const game = quietCourt();
    const from = { x: at(200), y: 70 };
    throwSun(game, { from, to: at(110), lasts: 96 });
    const [ball] = game.projectiles;
    let inReach = 0;
    for (let i = 0; i < 95; i++) {
      runTicks(game, 1);
      inReach += ball.floor - ball.y < 74 ? 1 : 0;
    }

    expect(inReach).toBeGreaterThanOrEqual(20);
    expect(ball.x).toBeCloseTo(ball.to, 0);
  });

  it('a ball that splits leaves two small ones, that hop to both sides', () => {
    const game = quietCourt();
    throwSun(game, { from: { x: at(200), y: 70 }, to: at(190), lasts: 60, splits: true });
    runTicks(game, 64);
    const sparks = game.projectiles.filter(({ kind }) => kind === 'wardenSpark');
    expect(sparks.map(({ to }) => Math.round(to - at(190)))).toEqual([-62, 62]);
    runTicks(game, 80);
    expect(game.projectiles).toHaveLength(0);
  });
});
