import { stepsGone } from '../../sim/hazards/boat-cues.js';

const loopFrame = ({ from, frames, period }, tick) => from + (Math.floor(tick / period) % frames);

// while its boat is hushed (`hush`: { from, to }) a loop that swings, a bell, goes on to where it hangs
// straight, stays there, and sets off again from there
function hushedTick({ frames, period }, { hush, tick }) {
  const half = (frames / 2) * period;
  const [still, again] = [hush.from, hush.to].map((at) => Math.ceil(at / half) * half);

  return tick >= still && tick < again ? still : tick;
}

const swingFrame = (loop, { boat, tick }) =>
  loopFrame(loop, boat.hush ? hushedTick(loop, { hush: boat.hush, tick }) : tick);

// up, held there, and back down the same way; null once it is over
function raisedFrame({ from, frames, period, hold }, age) {
  const up = frames * period;
  if (age < up) {
    return from + Math.floor(age / period);
  }

  const down = age - up - hold;
  if (down < 0) {
    return from + frames - 1;
  }

  return down < up ? from + frames - 1 - Math.floor(down / period) : null;
}

const trunkFrame = ({ raises }, { boat, tick }) =>
  raises && boat.calledAt !== undefined ? raisedFrame(raises, tick - boat.calledAt) : null;

// how long after it was heard, landing, a beast's trunk is down again and it turns to the water
const callOver = ({ frames, period, hold }) => 2 * frames * period + hold;

// down to the water once, then from there up to its mouth and back, again and again
function drinkFrame({ from, frames, lowers, period, dips, swallows }, age) {
  const lowering = (lowers - 1) * period;
  if (age < lowering) {
    return from + Math.floor(age / period);
  }

  const dip = from + lowers - 1;
  const curls = frames - lowers;
  const way = (curls - 1) * period;
  const since = (age - lowering) % (dips + swallows + 2 * way);
  const up = Math.ceil((Math.min(since - dips, way) + 1) / period);
  const down = Math.ceil((since - dips - way - swallows + 1) / period);

  return dip + Math.max(0, up) - Math.max(0, down);
}

// null until it has landed where there is water, and called
function atWater({ drinks, raises }, { boat, tick }) {
  if (!drinks || !boat.drinks || !boat.hasLanded) {
    return null;
  }

  const age = tick - boat.calledAt - callOver(raises) - drinks.after;

  return age >= 0 ? drinkFrame(drinks, age) : null;
}

const walkFrame = ({ walks }, { boat, gait }) => walks + (stepsGone(boat, gait) % gait.frames);

// once, from the moment the trunk is right up
function sprayFrame({ raised, frames, period }, { boat, tick }) {
  const age = boat.sprays ? tick - boat.calledAt - raised.frames * raised.period : -1;

  return age >= 0 && age < frames * period ? Math.floor(age / period) : null;
}

// a cart nobody saw go over lies there already
const toppleFrame = ({ frames, period }, { boat, tick }) =>
  Math.min(frames - 1, Math.floor((tick - (boat.tippedAt ?? -Infinity)) / period));

// he is off at once: the timber must not come down on him
const BOLT = 8;

// how far what `flees` a wreck has run from it: off from a stand, then at one pace
export function wayFled({ speed }, { boat, tick }) {
  const age = tick - (boat.tippedAt ?? tick);

  return age < BOLT ? (speed * age * age) / (2 * BOLT) : speed * (age - BOLT / 2);
}

// its trot goes on from the step it stood in before the cart
function fleeFrame(flees, { boat, tick }) {
  if (boat.tippedAt === undefined) {
    return null;
  }

  const way = (boat.way ?? 0) + wayFled(flees, { boat, tick });

  return Math.floor(way / flees.stride) % flees.frames;
}

// which frame of its strip a boat's picture shows: its raised trunk after it has called, its walk by
// the way gone while it moves, else its loop of standing still, or the one it never leaves; null for none
export function pictureFrame(picture, { boat, gait, tick }) {
  if (picture.sprays) {
    return sprayFrame(picture.sprays, { boat, tick });
  }

  if (picture.flees) {
    return fleeFrame(picture.flees, { boat, tick });
  }

  if (picture.topples) {
    return toppleFrame(picture.topples, { boat, tick });
  }

  const raised = trunkFrame(picture, { boat, tick }) ?? atWater(picture, { boat, tick });
  if (raised !== null) {
    return raised;
  }

  if (picture.loops) {
    return swingFrame(picture.loops, { boat, tick });
  }

  if (picture.stands && !boat.moving) {
    return loopFrame(picture.stands, tick);
  }

  return picture.walks === undefined ? 0 : walkFrame(picture, { boat, gait });
}
