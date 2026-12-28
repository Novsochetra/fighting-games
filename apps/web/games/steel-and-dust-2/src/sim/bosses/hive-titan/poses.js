import { HAND_POSES, LOOKS, WAY_HOLD } from '../../../data/enemies/hive-titan-poses.js';
import { lastOf } from '../../../lib/lists.js';

const tableOf = (part) => (part.side ? HAND_POSES : LOOKS);

function upFrom(table, pose) {
  const line = [pose];
  while (table[lastOf(line)].by) {
    line.push(table[lastOf(line)].by);
  }

  return line;
}

// the frames between two poses: back down the ways to the one both are reached from, then up again
export function wayBetween(table, from, to) {
  const down = upFrom(table, from);
  const up = upFrom(table, to);
  const meeting = down.find((pose) => up.includes(pose));
  const back = down
    .slice(0, down.indexOf(meeting))
    .flatMap((pose) => [...table[pose].way].reverse());
  const on = up.slice(0, up.indexOf(meeting)).reverse();

  return [...back, ...on.flatMap((pose) => table[pose].way)];
}

export function show(part, pose) {
  if (part.pose === pose) {
    return;
  }

  Object.assign(part, { way: wayBetween(tableOf(part), part.pose, pose), pose, posed: 0 });
}

// at once, as a blow falls or a face that was not there appears
export function strikePose(part, pose) {
  Object.assign(part, { way: [], pose, posed: 0 });
}

// the frame a part shows this tick, [strip, index]
export function playPose(part) {
  const wayFrame = part.way[Math.floor(part.posed / WAY_HOLD)];
  part.posed++;
  if (wayFrame) {
    part.frame = wayFrame;

    return;
  }

  if (part.way.length) {
    Object.assign(part, { way: [], posed: 0 });
  }

  const { strip, loop, hold } = tableOf(part)[part.pose];
  part.frame = [strip, loop[Math.floor(part.posed / hold) % loop.length]];
}
