import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { HUD_BOTTOM } from './top-bar.js';

// what is written over the fight keeps this far off the picture's edges and the panels
const EDGE = 4;
// and two pieces of it this far apart: their dark edges, two pixels of it and three under them, and as much of the
// picture between those
const AIR = { x: 5, y: 6 };
const STEP = { x: 8, y: 6 };
const REACH = { x: 10, y: 11 };
// a spot over its own is worth more than one as far under it, and one beside it a little less
const ASIDE = 1.25;
const UNDER = 8;

const steps = (reach) => Array.from({ length: 2 * reach + 1 }, (_, i) => i - reach);

const costOf = ({ x, y }) => Math.abs(y) + Math.abs(x) * ASIDE + (y > 0 ? UNDER : 0);

const SHIFTS = steps(REACH.y)
  .flatMap((row) => steps(REACH.x).map((column) => ({ x: column * STEP.x, y: row * STEP.y })))
  .sort((one, other) => costOf(one) - costOf(other));

export const meets = (one, other) =>
  one.left < other.left + other.width + AIR.x &&
  other.left < one.left + one.width + AIR.x &&
  one.top < other.top + other.height + AIR.y &&
  other.top < one.top + one.height + AIR.y;

export const isFree = (box, taken) => !taken.some((other) => meets(box, other));

export const shifted = (box, { x, y }) => ({ ...box, left: box.left + x, top: box.top + y });

// the box moved in from the edge it runs over, whole pixels and all
export function heldInView(box) {
  const { left, top, width, height } = box;
  const right = VIEW_WIDTH - EDGE - width;
  const low = VIEW_HEIGHT - EDGE - height;

  return {
    ...box,
    left: Math.round(Math.max(EDGE, Math.min(left, right))),
    top: Math.round(Math.max(HUD_BOTTOM + EDGE, Math.min(top, low))),
  };
}

const isHeld = (box) => {
  const { left, top } = heldInView(box);

  return left === box.left && top === box.top;
};

// the nearest place to its own where a box lies on nothing that is `taken`; null where there is none
export function freeSpot(box, taken) {
  const own = heldInView(box);

  for (const shift of SHIFTS) {
    const spot = shifted(own, shift);
    if (isHeld(spot) && isFree(spot, taken)) {
      return spot;
    }
  }

  return null;
}
