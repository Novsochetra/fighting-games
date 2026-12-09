import { heroesOf } from '../coop/heroes.js';
import { takeOwnWeapon } from '../fighters/loadout.js';
import { placeOnGround } from '../fighters/terrain-motion.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { cameraTarget } from './camera.js';
import { selectMission } from './flow.js';
import { missionOf } from './mission.js';

function zoneIndexAt(zones, x) {
  const index = zones.findIndex((zone) => x < zone.right);

  return index === -1 ? zones.length - 1 : index;
}

const keepNothing = () => {};

// a road played from the map editor is a test, not a run: it keeps nothing in the player's saved
// run, records or local board, sends nothing to the online board, and passes the zones before it
export function startAt(game, { mission, x }, testPorts = {}) {
  game.io = {
    ...game.io,
    saveRun: keepNothing,
    saveRecords: keepNothing,
    saveLeaderboard: keepNothing,
    runStarted: keepNothing,
    ...testPorts,
  };

  selectMission(game, mission);

  const road = missionOf(game);
  const spot = Math.min(Math.max(x, 0), road.length);
  game.stage.zoneIndex = zoneIndexAt(road.zones, spot);
  for (const hero of heroesOf(game)) {
    takeOwnWeapon(game, hero);
    hero.x = spot;
    placeOnGround(game.terrain, hero);
    refreshPose(hero);
  }

  game.camera.x = cameraTarget(game);
  Object.assign(game, { mode: 'play', hint: null });
}
