import { findLast } from '../../lib/lists.js';
import { bankOf } from '../bosses/false-naga-bank.js';
import { across, pavingOf, waterOverIt } from '../bosses/false-naga-places.js';

// how each string flies along: where it comes up, and its hops as [to, how high over the line between
// its two ends, ticks], all offsets from the screen's left wall. Low over the stones, at a hero's knee
// to his waist, so that none of them ever crosses its face
const WAYS = {
  right: {
    start: 210,
    hops: [
      [186, 34, 30],
      [116, 13, 32],
      [46, 13, 32],
      [-18, 30, 30],
    ],
  },
  left: {
    start: 25,
    hops: [
      [64, 34, 32],
      [134, 13, 32],
      [186, 18, 26],
      [212, 22, 26],
    ],
  },
  bank: {
    start: 366,
    hops: [
      [326, 34, 32],
      [276, 13, 28],
      [240, 20, 24],
    ],
  },
};
// they start and end this far under the water, and stay so far over what they come down on
const DEEP = 12;
const LOW = 3;

function floorAt(game, x) {
  const bank = bankOf(game);
  const { left, right, row } = x < bank.left ? pavingOf(game) : bank;
  const slab = game.terrain.platforms.find((deck) => x > deck.x && x < deck.x + deck.width);
  const isWater = x < left || x > right;
  if (slab && !isWater) {
    return { row: slab.y, isWater: false };
  }

  return isWater ? { row: waterOverIt(game, x), isWater } : { row, isWater };
}

function landing(game, x) {
  const { row, isWater } = floorAt(game, x);

  return { x, y: isWater ? row + DEEP : row - LOW, isWater, row };
}

function comingUp(game, x) {
  const row = waterOverIt(game, x);

  return { x, y: row + DEEP, isWater: true, row };
}

// the hops of a string, from one landing to the next, as `[{ from, to, high, ticks, since }]`
export function wayOf(game, end) {
  let from = comingUp(game, across(game, WAYS[end].start));
  let since = 0;

  return WAYS[end].hops.map(([offset, high, ticks]) => {
    const to = landing(game, across(game, offset));
    const hop = { from, to, high, ticks, since };
    from = to;
    since += ticks;

    return hop;
  });
}

export const hopAt = ({ hops, time }) => findLast(hops, ({ since }) => since <= time) ?? hops[0];

const shareOfHop = (drone) => {
  const { since, ticks } = hopAt(drone);

  return Math.min(1, Math.max(0, (drone.time - since) / ticks));
};

export function pointOf(drone) {
  const { from, to, high } = hopAt(drone);
  const share = shareOfHop(drone);

  return {
    x: from.x + (to.x - from.x) * share,
    y: from.y + (to.y - from.y) * share - 4 * high * share * (1 - share),
  };
}

// how steeply it goes just now: less than nothing on its way up
export function steepnessOf(drone) {
  const { from, to, high } = hopAt(drone);
  const down = to.y - from.y - 4 * high * (1 - 2 * shareOfHop(drone));

  return down / Math.abs(to.x - from.x);
}

export function shadowRow(game, x) {
  const { row, isWater } = floorAt(game, x);

  return isWater ? null : row;
}
