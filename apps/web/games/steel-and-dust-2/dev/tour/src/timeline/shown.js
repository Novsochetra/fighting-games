import { VIEW_WIDTH } from '../../../../src/config.js';
import { exitWaiting } from '../../../../src/sim/stage/exits.js';
import { riderDrift } from '../../../../src/sim/stage/ride-motion.js';
import { rideSlice, sliceOf } from './film-strip.js';
import { rideShown } from './ride-preview.js';
import { rideLabel, rideStretches } from './road.js';

function roadSlice(game, mission) {
  const cameraX = Math.round(game.camera.x);
  // a cleared zone's last screen, held for its lift, is the end of that stretch of road
  const roadEnd = exitWaiting(game) ? cameraX + VIEW_WIDTH : mission.length;
  const slice = sliceOf(cameraX, { roadFrom: game.stage.roadFrom ?? 0, length: roadEnd });

  return { at: cameraX + slice.from, ...slice };
}

export function sliceShown(game, mission) {
  const ride = rideShown(game);
  if (!ride) {
    return roadSlice(game, mission);
  }

  const { exit } = game.stage;
  const stretch = rideStretches(mission).find(({ zone }) => zone === ride.zone);

  return rideSlice(stretch, ride.share, exit.to.screenX + riderDrift(exit));
}

export function whereShown(game, mission) {
  const ride = rideShown(game);
  if (ride) {
    return rideLabel(mission, ride);
  }

  const zone = mission.zones[game.stage.zoneIndex];

  return `${zone?.label ?? ''} · x ${Math.round(game.player.x)}`;
}
