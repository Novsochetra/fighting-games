import { createTour, restartTour, tourFrame } from '../../dev/tour/src/tour.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { runTick } from '../../src/sim/tick.js';
import { seededRandom } from './seeded-random.js';
import { createTestGame } from './test-game.js';

const LIMIT = 30000;

// the tour's autopilot plays a road from its first door to its last, and the last wave each zone let
// loose is kept; the caller sets Math.random back
export function playDoorToDoor(mission, { hero, difficulty, seed }) {
  Math.random = seededRandom(seed);
  const game = createTestGame({ settings: { hero, difficulty } });
  selectMission(game, mission.index);
  startPlay(game);
  const tour = createTour();
  restartTour(tour, mission.index);

  const waves = mission.zones.map(() => -1);
  for (let ticks = 0; ticks < LIMIT && !tour.ended; ticks++) {
    game.tickCount++;
    tourFrame(tour, game);
    runTick(game);
    const { zoneIndex, waveIndex } = game.stage;
    if (game.missionIndex === mission.index && zoneIndex < waves.length) {
      waves[zoneIndex] = Math.max(waves[zoneIndex], waveIndex);
    }
  }

  return { ended: tour.ended, stuck: tour.stuck, waves };
}

export const everyWaveOf = (mission) => mission.zones.map((zone) => zone.waves.length - 1);
