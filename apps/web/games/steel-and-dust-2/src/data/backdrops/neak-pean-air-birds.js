import { frames } from './neak-pean-air-kit.js';

const BEATS = 8;
const POSES = ['bank', 'land-0', 'land-1', 'stand-0', 'stand-1', 'stand-2', 'stand-3'];

// how many ticks each bird flies behind the leader, and how far beside his line: never even
const LATE = [0, 21, 34, 66, 80, 119, 131];
const OFF = [0, -4, 5, -9, 9, -13, 14];
const BEAT_TICKS = [7, 6, 7, 8, 6, 7, 8];

const FAR = { sprite: 'air-egret-far', ticks: 900 };

// the status bars stand over the rows above it
const CLEAR_OF_BARS = 52;
const clear = ([x, y]) => [x, Math.max(CLEAR_OF_BARS, y)];

// egrets on the wing far off, across the screen from one spot to the other on a long curve. They pass
// behind the scene's layers whatever plane they are asked on
export function flock(from, to, { count = 4, every = 1600, start = 0 } = {}) {
  const { sprite, ticks } = FAR;
  const middle = [(from[0] + to[0]) / 2, (from[1] + to[1]) / 2 - 7];
  const line = [from, middle, to].map(clear);

  return Array.from({ length: count }, (_, i) => ({
    frames: frames(sprite, BEATS),
    poses: { glide: [`${sprite}-glide`] },
    period: BEAT_TICKS[i % BEAT_TICKS.length],
    phase: i * 19,
    parallax: 0,
    behindLayers: true,
    path: {
      kind: 'flight',
      line,
      ticks,
      every: Math.max(every, ticks + LATE[LATE.length - 1]),
      start,
      late: LATE[i % LATE.length] * 0.75,
      off: OFF[i % OFF.length],
      bird: i,
    },
  }));
}

// the same birds, each with a delay and a distance off the leader's line of its own
export const spaced = (birds, apart) =>
  birds.map((bird, i) => ({ ...bird, path: { ...bird.path, ...apart[i] } }));

// a picture is laid by its middle, and the bird in it stands on its last row
const VISITOR = { sprite: 'air-egret-mid', feet: 13 };
// the same bird on the far side of the paddies: 16 px tall and in their haze
export const FAR_VISITOR = { sprite: 'air-egret-far', feet: 11 };

// one egret that flies in from `from`, lands with its feet on `spot`, looks round and fishes there,
// and leaves toward `to`, all three zone spots on the plane's own parallax: 20 px tall, for a plane
// behind the road
export function visitor(from, [x, foot], to, options = {}) {
  const { stay = 900, every = 2100, start = 0, parallax, look = VISITOR } = options;
  const { sprite, feet } = look;

  return {
    frames: frames(sprite, BEATS),
    poses: Object.fromEntries(['glide', ...POSES].map((pose) => [pose, [`${sprite}-${pose}`]])),
    period: 6,
    parallax,
    path: {
      kind: 'visit',
      from,
      spot: [x, foot - feet],
      to,
      come: 260,
      stay,
      go: 240,
      every: Math.max(every, stay + 500),
      start,
    },
  };
}
