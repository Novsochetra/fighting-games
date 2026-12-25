import { clamp, lerp, noise3 } from '../../sim/core.js';
import { along, dot, minus } from '../vectors.js';
import { BLEND, FLOOR_BLEND, FLOOR_ROLL, ROUGH } from './cave-shape.js';

export function smoothLeast(one, other, soft) {
  const near = Math.max(soft - Math.abs(one - other), 0) / soft;

  return Math.min(one, other) - near * near * soft * 0.25;
}

export const smoothMost = (one, other, soft) => -smoothLeast(-one, -other, soft);

const waves = (at, list, seed) =>
  list.reduce(
    (sum, { width, reach }, i) =>
      sum + reach * noise3(at[0] / width, at[1] / width, at[2] / width, seed + i),
    0,
  );

function tubeSpace(at, tube, { rough, roll }) {
  const [x, y, deep] = tube.way;
  const from = minus(at, tube.from);
  const share = clamp((from[0] * x + from[1] * y + from[2] * deep) / tube.longSquared);
  const wide = lerp(tube.wide, tube.wideEnd, share);
  const off = [from[0] - x * share, from[1] - y * share, from[2] - deep * share];
  const wall = Math.hypot(off[0], off[1], off[2]) - wide + rough * Math.min(1, wide / 6);
  const floor = -dot(off, tube.up) - wide * tube.floor + roll;

  return smoothMost(wall, floor, FLOOR_BLEND);
}

function roomSpace(at, room, { rough, roll }) {
  const off = minus(at, room.at);
  const high = dot(off, room.up);
  const flat = Math.sqrt(Math.max(0, dot(off, off) - high * high));
  const reached = Math.hypot(flat / room.wide, high / room.tall);
  const slope = Math.hypot(flat / (room.wide * room.wide), high / (room.tall * room.tall));
  const wall = slope > 1e-6 ? (reached * (reached - 1)) / slope : -Math.min(room.wide, room.tall);

  return smoothMost(wall + rough, -high - room.floor + roll, FLOOR_BLEND);
}

function columnSpace(at, column) {
  const from = minus(at, column.from);
  const high = dot(from, column.up);
  const share = clamp(high / column.tall);
  const waist = 1 - 2 * Math.abs(share - 0.5);
  const flat = Math.hypot(...along(from, column.up, -high));

  return flat - column.wide * (1.35 - 0.95 * Math.sqrt(waist));
}

const joined = (at, waviness, { tubes, rooms }) => {
  let space = 1e3;
  for (const room of rooms) {
    space = smoothLeast(space, roomSpace(at, room, waviness), BLEND);
  }

  for (const tube of tubes) {
    space = smoothLeast(space, tubeSpace(at, tube, waviness), BLEND);
  }

  return space;
};

// how far a point is from the rock: below zero in the open air of the cave, above zero in the stone
export function caveSpace(plan, at) {
  const waviness = {
    rough: waves(at, ROUGH, plan.noise),
    roll: waves(at, FLOOR_ROLL, plan.noise + 5),
  };
  let space = joined(at, waviness, plan);

  for (const column of plan.columns) {
    space = smoothMost(space, -columnSpace(at, column) + waviness.rough * 0.25, 1.4);
  }

  return space;
}

const isNear = (space, reach) => space < reach;

export function nearPart(plan, at, reach) {
  const calm = { rough: 0, roll: 0 };

  return {
    ...plan,
    rooms: plan.rooms.filter((room) => isNear(roomSpace(at, room, calm), reach)),
    tubes: plan.tubes.filter((tube) => isNear(tubeSpace(at, tube, calm), reach)),
    columns: plan.columns.filter((column) => isNear(columnSpace(at, column), reach)),
  };
}

export function slopeAt(plan, at, step = 0.35) {
  const slope = [0, 1, 2].map((axis) => {
    const [ahead, behind] = [at.slice(), at.slice()];
    ahead[axis] += step;
    behind[axis] -= step;

    return caveSpace(plan, ahead) - caveSpace(plan, behind);
  });
  const long = Math.hypot(...slope) || 1;

  return slope.map((part) => part / long);
}
