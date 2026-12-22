import { isRiding } from '../../../../src/sim/stage/exits.js';
import { rideProgress } from '../../../../src/sim/stage/ride-motion.js';
import { startRide } from '../../../../src/sim/stage/ride.js';
import { runTick } from '../../../../src/sim/tick.js';
import { rideSpotAt, rideStretches } from './road.js';
import { seekTo } from './seek.js';

// a paused tour runs one tick to draw the spot it moved to, which must not end the ride
const LAST_TICKS = 2;

// a ride is played up to the spot asked for, as its shakes, jolts and dust come from the ticks
// before it; its sounds would all go off at once
function playUnheard(game, ticks) {
  const { io } = game;
  game.io = { ...io, sfx: () => {} };

  for (let i = 0; i < ticks; i++) {
    runTick(game);
  }

  game.io = io;
}

// a ride that raiders come aboard stops until they are beaten, so it is played to its spot without
// them; the ones due further on still come once the tour goes on
function playPastFights(game, ticks) {
  const ride = game.stage.exit;
  const { fights } = ride;
  if (!fights) {
    playUnheard(game, ticks);

    return;
  }

  ride.fights = [];
  playUnheard(game, ticks);
  ride.fights = fights.filter(({ at }) => at > rideProgress(ride));
}

// the heroes ride out of the zone as if they had just boarded, `share` of the way through
export function seekRide(game, mission, { zone, share }) {
  const { exit } = mission.zones[zone];
  seekTo(game, mission, exit.x + exit.width / 2);
  Object.assign(game, { particles: [], effects: [], floaters: [], slowMotion: 0, ultFreeze: 0 });
  game.camera.x = exit.fromCameraX;

  startRide(game, exit);
  playPastFights(game, Math.min(Math.round(share * exit.ride), exit.ride - LAST_TICKS));
}

export function seekAlong(game, mission, x) {
  const ride = rideSpotAt(mission, x);
  if (ride) {
    seekRide(game, mission, ride);
  } else {
    seekTo(game, mission, x);
  }
}

export function rideShown(game) {
  if (!isRiding(game)) {
    return null;
  }

  const { time, length } = game.stage.exit;

  return { zone: game.stage.zoneIndex, share: time / length };
}

// the heroes stand in the zone ahead from a ride's first tick, so on the timeline the ride's own
// time says how far they are
export function shownX(game, mission) {
  const ride = rideShown(game);
  if (!ride) {
    return game.player.x;
  }

  const { from, to } = rideStretches(mission).find(({ zone }) => zone === ride.zone);

  return from + (to - from) * ride.share;
}
