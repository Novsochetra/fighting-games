import { RIDE_CUES } from '../../data/phnom-banan-ride-cues.js';
import { rideProgress } from './ride-motion.js';

const passes = (every, [before, now]) => Math.floor(now / every) > Math.floor(before / every);

function isDue({ at, share, every }, { time, before, now }) {
  if (every) {
    return passes(every, [before, now]);
  }

  return share ? before < share && now >= share : time === at;
}

export function cueRide(game, ride) {
  const cues = RIDE_CUES[ride.art];
  // raiders hold a ride on one tick for as long as they are aboard, and it sounds only once
  if (!cues || ride.cuedAt === ride.time) {
    return;
  }

  ride.cuedAt = ride.time;
  const way = {
    time: ride.time,
    before: rideProgress({ ...ride, time: ride.time - 1 }),
    now: rideProgress(ride),
  };

  for (const cue of cues.filter((each) => isDue(each, way))) {
    game.io.sfx(cue.sound);
  }
}
