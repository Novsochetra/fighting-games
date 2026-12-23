import { afterAll, afterEach, beforeEach, describe, expect, it } from 'vitest';
import { crackSlab } from '../../../src/sim/hazards/slabs.js';
import { tick } from '../../../src/sim/tick.js';
import { COURT_ZONE, HALL_ZONE, TERRACE_ZONE, herGame, herRoad } from '../../support/her-road.js';
import { createRecordedRenderer } from '../../support/recorded-view.js';
import { seededRandom } from '../../support/seeded-random.js';

const originalRandom = Math.random;
const { leave } = herRoad();

beforeEach(() => {
  Math.random = seededRandom(77);
});

afterEach(() => {
  Math.random = originalRandom;
});

afterAll(leave);

// a stretch of play drawn frame by frame, asking nothing of chance while it is drawn
function play(game, ticks, { runs = true } = {}) {
  const recordFrame = createRecordedRenderer();
  const frames = [];
  const simulated = Math.random;
  for (let i = 0; i < ticks; i++) {
    Math.random = simulated;
    game.fighters = [game.player];
    game.input.held.right = runs && i % 90 < 60;
    tick(game);

    // the camera's own shake is the one thing that is rolled as it is drawn
    game.camera.shakeTime = 0;
    Math.random = () => {
      throw new Error('drawing asked something of chance');
    };
    frames.push(recordFrame(game));
  }

  Math.random = simulated;

  return frames;
}

describe('a road with her light, waded water, lamps, a swinging block and weak stones', () => {
  it('is drawn all the way through its hall', () => {
    const { game } = herGame(HALL_ZONE, 280);

    expect(play(game, 60)).toHaveLength(60);
    expect(game.wading.rings.length).toBeGreaterThan(0);
  });

  it('is drawn over its terrace as the stones of the roof go', () => {
    const { game, zone } = herGame(TERRACE_ZONE, 180);
    play(game, 60);
    expect(game.derricks[0].state).toBe('swinging');

    game.player.x = zone.left + 560;
    game.player.y = game.slabs[0].y;
    crackSlab(game, game.slabs[0]);
    play(game, 80);
    expect(game.slabs[0].state).toBe('broken');
  });

  it('is drawn as its court goes dark', () => {
    const { game } = herGame(COURT_ZONE, 100);

    expect(play(game, 240, { runs: false })).toHaveLength(240);
    expect(game.lamps.filter(({ turn, lit }) => turn !== undefined && lit === 0)).toHaveLength(3);
  });
});
