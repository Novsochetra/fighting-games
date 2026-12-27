import { rideProgress, riderFloor } from '../../sim/stage/ride-motion.js';

const fallenBy = ({ over, ahead }, progress) =>
  over * Math.sin(Math.PI * progress) + ahead * progress * progress;

// `follow`: how much of the heroes' way across the screen it goes with them, `spread` how far it is flung aside
function acrossBy({ follow = 1, spread = 0 }, { ride, progress }) {
  const drift = ride.to.screenX - ride.from.screenX;

  return (drift * follow + spread) * progress;
}

// where a stone of a floor that fell is on the screen: it falls with the heroes who stood on it, from where it lay (`at`,
// from the hole's left edge and the walk line). On the way one hangs back over them or runs on under them (`over`, px at
// the middle of the fall), and all come down before they do (`ahead`)
export function pathAt(stone, ride) {
  const progress = rideProgress(ride);

  return {
    x: Math.round(ride.from.screenX + stone.at[0] + acrossBy(stone, { ride, progress })),
    y: Math.round(riderFloor(ride) + stone.at[1] + fallenBy(stone, progress)),
  };
}
