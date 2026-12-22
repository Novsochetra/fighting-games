import { describe, expect, it } from 'vitest';
import { DRIFT_LOG } from '../../../src/data/lake-hazards.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { launchDriftLog, updateDriftLogs } from '../../../src/sim/hazards/drift-logs.js';
import { standsAboard } from '../../../src/sim/hazards/boat-motion.js';
import { raiderOn } from '../../support/lake-game.js';
import { routeGame, startAt, step } from '../../support/route-walker.js';
import { runTicks } from '../../support/test-game.js';

const PHNOM_DA = MISSIONS.find((mission) => mission.theme === 'phnomDa');
const CANAL = PHNOM_DA.zones.findIndex((zone) => zone.scene === 'canal');
const LAKE = PHNOM_DA.terrain.water.find((span) => span.lake);

// a raider near the prow of the canal's ferry, well out on the water, with a log just ahead of him
function logAheadOfFerry() {
  const { game } = routeGame('phnomDa', CANAL);
  startAt(game, LAKE.from + 50);
  game.lakeRaid.clock = -Infinity;
  step(game, 200);

  const ferry = game.boats.find(({ kind }) => kind === 'pdFerry');
  const raider = raiderOn(game, 'knife', { x: ferry.x + ferry.width - 10, y: ferry.y });
  Object.assign(raider, { state: 'walk', facing: 1 });
  launchDriftLog(game);
  game.lakeRaid.logs[0].x = raider.x + DRIFT_LOG.halfWidth + 10;

  return { game, ferry, raider };
}

describe('a raider who hops a log at the prow of a ferry that carries the air over it', () => {
  it('comes down aboard her, not in the water past her prow', () => {
    const { game, ferry, raider } = logAheadOfFerry();

    updateDriftLogs(game);
    expect(raider.airborne).toBe(true);
    for (let tick = 0; tick < 120 && raider.airborne; tick++) {
      Object.assign(game.player, { invincible: 99 });
      runTicks(game, 1);
    }

    expect(raider.state).not.toBe('ko');
    expect(standsAboard(ferry, raider)).toBe(true);
  });
});
