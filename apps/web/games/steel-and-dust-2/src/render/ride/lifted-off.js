// ticks the rope takes up the weight before the cradle leaves the ground, ticks it gathers way in,
// and the rows a tick it goes at from then on
const TAKES_UP = 14;
const GATHERS = 70;
const SPEED = 1.8;

// how many rows a carrier that is hoisted up again behind the heroes (`liftsOff`, sim/stage/lift-off.js)
// hangs over where it set them down; one zone further on it has long gone
export function liftedOff(stage, exit, index) {
  if (!exit.liftsOff || stage.zoneIndex <= index) {
    return 0;
  }

  if (stage.zoneIndex > index + 1) {
    return Infinity;
  }

  const time = (stage.liftOff ?? 0) - TAKES_UP;
  if (time <= 0) {
    return 0;
  }

  const gathering = Math.min(time, GATHERS);

  return Math.round(SPEED * (gathering ** 2 / (2 * GATHERS) + time - gathering));
}
