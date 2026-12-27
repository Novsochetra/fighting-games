import { wayInSteps } from '../../../sim/hazards/boat-cues.js';

const IDLE_TICKS = 110;
// a ring round a leg that stands still goes this many steps of the gait before the next one starts
const IDLE_STEPS = 13;

const turnsOf = (value, span) => ((value % span) + span) % span;

function swungTo(since, { frames, stride, down }) {
  const share = (since - down) / (frames - down);

  return -stride * down * (1 - share);
}

// where one leg of a beast or a wheel is, by its last footfall: `x` its own place, `ring` the spot of the water it came
// down on, `age` the steps since. What stands sends out a ring now and then, each leg in its own time
function legAt(boat, { gait, fall, tick }) {
  const [frame, dx] = fall;
  const since = turnsOf(wayInSteps(boat, gait) - frame, gait.frames);
  const isDown = since < gait.down;
  const x = boat.x + dx + (isDown ? -gait.stride * since : swungTo(since, gait));
  if (!boat.moving) {
    const age = (turnsOf(tick + dx * 7, IDLE_TICKS) / IDLE_TICKS) * IDLE_STEPS;

    return { x, ring: x, age, isDown: true, stands: true };
  }

  return { x, ring: boat.x + dx - gait.stride * since, age: since, isDown };
}

export const legsOf = (boat, gait, tick) =>
  gait.falls.map((fall) => legAt(boat, { gait, fall, tick }));
