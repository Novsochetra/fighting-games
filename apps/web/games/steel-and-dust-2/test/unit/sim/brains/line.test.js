import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { RIVER_CREW } from '../../../../src/data/missions/specs/25-neak-pean-crew.js';
import { keepLine } from '../../../../src/sim/brains/enemy/line.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { besideHero, standing, step } from '../../../support/river-crew.js';
import { seededRandom } from '../../../support/seeded-random.js';
import { createPlayingGame } from '../../../support/test-game.js';

const originalRandom = Math.random;
const { first, apart, boardApart, step: pace } = RIVER_CREW.line;
// in the middle of the causeway's long level stretch
const HERO = 640;

beforeEach(() => {
  Math.random = seededRandom(77);
});

afterEach(() => {
  Math.random = originalRandom;
});

// raiders who have no turn to come, `ticks` after they were put there
function waiting(places, ticks = 200, each = () => {}) {
  const scene = standing('causeway', HERO);
  const { game } = scene;
  // none leaps over him to the other side (flank.js)
  game.stage.flankedAt = Infinity;
  const raiders = besideHero(scene, HERO, places);
  step(game, ticks, (tick) => {
    raiders.forEach(({ ai }) => Object.assign(ai, { cooldown: 99 }));
    each(raiders, tick);
  });

  return { game, raiders, off: raiders.map(({ x }) => Math.abs(x - game.player.x)) };
}

describe('raiders who wait for their turn on this road', () => {
  it('stand one behind the other, never in one another', () => {
    const { off } = waiting([
      ['oarsman', 70],
      ['diver', 74],
    ]);
    const [near, far] = [...off].sort((one, other) => one - other);

    expect(near).toBeGreaterThan(first - 8);
    expect(far - near).toBeGreaterThan(apart - 8);
  });

  it('give one who holds a board more room', () => {
    const { off } = waiting([
      ['prow', 60],
      ['oarsman', 64],
    ]);

    expect(Math.abs(off[0] - off[1])).toBeGreaterThan(boardApart - 8);
  });

  it('come on a step and draw back again, so that nobody stands about', () => {
    const seen = [];
    const places = [
      ['oarsman', 70],
      ['poler', -70],
    ];
    waiting(places, 320, ([oarsman], tick) => tick > 120 && seen.push(oarsman.x));

    expect(Math.max(...seen) - Math.min(...seen)).toBeGreaterThan(pace * 0.7);
  });
});

describe('a raider on any other road', () => {
  it('is left to his own spacing', () => {
    const game = createPlayingGame();
    const raider = spawnRaiderAt(game, 'poler', { x: game.player.x + 60, y: game.player.y });

    expect(keepLine(game, raider, 60)).toBe(false);
  });
});
