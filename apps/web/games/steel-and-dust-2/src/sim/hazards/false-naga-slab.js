import { findLast } from '../../lib/lists.js';
import { shareOf, smooth } from '../bosses/false-naga-timeline.js';

// a slab off its two pedestals on the backs of two drones, as [tick, out, down] from where it lay: it
// comes up with a jerk and sinks a little under its own weight at each heave. Over the pool it gets away
// from them, they catch it once more on the water, and it goes under
const WAY = [
  [0, 0, 0],
  [6, 0, -4],
  [11, 1, -2],
  [25, 5, -13],
  [31, 8, -10],
  [45, 22, -15],
  [51, 27, -11],
  [63, 40, 14],
  [70, 43, 18],
  [77, 45, 9],
  [83, 46, 10],
  [98, 47, 60],
];
// how far down its foremost end hangs, from each of these ticks: it tips as it gets away from them, they
// push it nearly level again, and it goes in end first
const TILTS = [
  [0, 0],
  [25, 1],
  [45, 2],
  [54, 4],
  [60, 6],
  [72, 4],
  [77, 2],
  [86, 4],
  [90, 6],
];
export const SLAB_DIPS = 66;
export const SLAB_DROPS = 88;
export const SLAB_TICKS = 98;

// which of a list of [tick, ...] marks `time` is on its way to, never the first of them
export const markAfter = (marks, time) =>
  Math.max(
    1,
    marks.findIndex(([at]) => at >= time),
  );

function slabWay(time) {
  const next = markAfter(WAY, time);
  const [from, out, down] = WAY[next - 1];
  const [until, outTo, downTo] = WAY[next];
  const share = smooth(shareOf({ from, until }, time));

  return {
    out: Math.round(out + (outTo - out) * share),
    down: Math.round(down + (downTo - down) * share),
  };
}

export const slabTilt = (time) => findLast(TILTS, ([at]) => at <= time)[1];

export function moveSlab(slab) {
  const { out, down } = slabWay(slab.time);
  slab.x = slab.from.x + slab.direction * out;
  slab.y = slab.from.y + down;
}
