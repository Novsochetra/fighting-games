import { findLast } from '../../../lib/lists.js';

export const COURT_GROUND = [
  [-300, 0],
  [-248, 0],
  [-248, 8],
  [-232, 8],
  [-232, 16],
  [-216, 16],
  [-216, 24],
  [-200, 24],
  // the terrace over the raiders' tunnel
  [-200, 32],
  [-72, 32],
  // down onto the left base, the kerb a gale to the left presses him against
  [-72, 24],
  [-56, 24],
  [-56, 16],
  [40, 16],
  // the fight's floor, 224 level
  [40, 0],
  [264, 0],
  // the rest house's base
  [264, 8],
  [384, 8],
];

export const COURT_HOLLOWS = [
  [-136, -120, 8, -24],
  [-120, -88, 16, -24],
  [-88, -72, 8, -24],
];

const riseAt = (offset) => findLast(COURT_GROUND, ([from]) => from <= offset)[1];

// a dressing list counts a lift from the ground under the piece, which has nine heights here; these say it
// from the road's own line: the rise its foot stands on
export const standing = ([offset, name, rise]) => [offset, name, rise - riseAt(offset)];

export const standingBehind = ([offset, name, rise]) => [
  offset,
  name,
  'behind',
  rise - riseAt(offset),
];
