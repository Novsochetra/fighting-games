import { DRIFT_LOG, GYRO } from '../../data/lake-hazards.js';
import { isConvoy } from './boat-motion.js';
import { updateBlasts } from './bomb-blast.js';
import { raiseDeckDevils, updateDeckDevils } from './deck-devils.js';
import { updateDeckFires } from './deck-fires.js';
import { launchDriftLog, updateDriftLogs } from './drift-logs.js';
import { launchGyro, updateGyro } from './gyro.js';
import { updateBombs } from './gyro-bombs.js';
import { currentZone } from '../stage/mission.js';

// what comes at the convoy across the open lake: logs drifting down on it, a gyrocopter's bombing
// runs and, over a dry bed, dust devils. Their clock runs only while the fight is out on the water and the boats sail
export function createLakeRaid() {
  return {
    clock: 0,
    logs: [],
    devils: [],
    gyro: null,
    bombs: [],
    blasts: [],
    fires: [],
    rings: [],
    spouts: [],
    passes: 0,
  };
}

function raidingZone(game) {
  const zone = game.arena ? currentZone(game) : null;
  const sailing = game.boats.some(
    (boat) => isConvoy(boat) && boat.sailing && boat.x < boat.mooring,
  );

  return zone?.lake && sailing ? zone : null;
}

const due = (clock, { first, every }) => clock >= first && (clock - first) % every === 0;

function launch(game, zone) {
  const raid = game.lakeRaid;
  raid.clock++;
  const drift = { ...DRIFT_LOG, ...zone.drift };
  if (zone.drift && due(raid.clock, drift)) {
    launchDriftLog(game, { flotsam: drift, count: (raid.clock - drift.first) / drift.every });
  }

  raiseDeckDevils(game, zone);
  if (zone.gyro && !raid.gyro && due(raid.clock, GYRO)) {
    launchGyro(game);
  }
}

export function updateLakeRaid(game) {
  const zone = raidingZone(game);
  if (zone) {
    launch(game, zone);
  }

  updateDriftLogs(game);
  updateDeckDevils(game);
  updateGyro(game);
  updateBombs(game);
  updateBlasts(game);
  updateDeckFires(game);
}
