import { afterEach, describe, expect, it } from 'vitest';
import { createTour, restartTour, tourFrame } from '../../../dev/tour/src/tour.js';
import { selectMission, startPlay } from '../../../src/sim/stage/flow.js';
import { runTick } from '../../../src/sim/tick.js';
import { PREAH_KHAN } from '../../support/preah-khan-route.js';
import { seededRandom } from '../../support/seeded-random.js';
import { createTestGame } from '../../support/test-game.js';

const { random } = Math;
const LIMIT = 30000;

// the tour's autopilot plays the road from the first door to the last, and what each zone let loose is kept
function playThrough({ hero, difficulty, seed }) {
  Math.random = seededRandom(seed);
  const game = createTestGame({ settings: { hero, difficulty } });
  selectMission(game, PREAH_KHAN.index);
  startPlay(game);
  const tour = createTour();
  restartTour(tour, PREAH_KHAN.index);

  const waves = PREAH_KHAN.zones.map(() => -1);
  let ticks = 0;
  for (; ticks < LIMIT && !tour.ended; ticks++) {
    game.tickCount++;
    tourFrame(tour, game);
    runTick(game);
    const { zoneIndex, waveIndex } = game.stage;
    if (game.missionIndex === PREAH_KHAN.index && zoneIndex < waves.length) {
      waves[zoneIndex] = Math.max(waves[zoneIndex], waveIndex);
    }
  }

  return { ended: tour.ended, stuck: tour.stuck, waves };
}

describe('Preah Khan from door to door', () => {
  afterEach(() => {
    Math.random = random;
  });

  it.each([
    { hero: 'moss', difficulty: 1, seed: 5 },
    { hero: 'angkor', difficulty: 2, seed: 6 },
  ])(
    'lets every wave loose, ends, and holds nobody up: $hero, $difficulty',
    (run) => {
      const { ended, stuck, waves } = playThrough(run);

      expect(stuck).toEqual([]);
      expect(ended).toBe(true);
      expect(waves).toEqual(PREAH_KHAN.zones.map((zone) => zone.waves.length - 1));
    },
    120000,
  );
});
