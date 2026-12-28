import { missionAt } from '../../../../src/data/missions/index.js';
import { sceneLoaded } from '../../../../src/render/scene-loaded.js';
import { lookAt } from '../editor/live-mission.js';
import { seekRide } from '../timeline/ride-preview.js';
import { rideArt, shareAt } from '../timeline/ride-space.js';
import { rideOf, stopFor } from './mark-places.js';

function lookOnRide({ game, handle, time }, zone, top) {
  const mission = missionAt(game.missionIndex);
  seekRide(game, mission, { zone, share: 0 });

  const ride = game.stage.exit;
  const backdrop = handle.view().backdrops[mission.theme];
  seekRide(game, mission, { zone, share: shareAt(ride, rideArt(backdrop, ride), top) });
  time.steps = 1;
}

function hold(context, isHeld) {
  context.time.paused = isHeld;
  context.refreshPause();
}

// a mission just started still has its art to load and its reveal to play, on the tour's own clock
const isInSight = ({ game, handle }) =>
  Boolean(handle.view()) && sceneLoaded(handle.view(), game) && !(game.fadeIn > 0);

export function arrive(context) {
  const { going } = context;
  if (!going || !isInSight(context)) {
    return;
  }

  context.going = null;
  hold(context, true);

  const stop = stopFor(going, context.stops);
  const ride = rideOf(going.zone);
  if (ride === null) {
    lookAt(context, stop.x);
  } else {
    lookOnRide(context, ride, stop.y);
  }
}

export function goToMark(context, mark) {
  context.going = mark;
  context.ensureStarted();
  if (!isInSight(context)) {
    hold(context, false);
  }

  arrive(context);
}
