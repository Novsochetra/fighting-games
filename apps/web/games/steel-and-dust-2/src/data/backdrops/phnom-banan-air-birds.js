import { frames, held, wingBeat } from './phnom-banan-air-kit.js';

// how many ticks each bird flies behind the leader, and how far beside his line: never even
const LATE = [0, 23, 37, 64, 83, 118, 137];
const OFF = [0, -4, 5, -9, 8, -12, 14];
const BEAT = [7, 6, 8, 7, 6, 8, 7];

const KINDS = {
  far: { sprite: 'air-egret-far', glide: 'air-egret-far-1', ticks: 960, spread: 0.8 },
  near: { sprite: 'air-egret-mid', glide: 'air-egret-mid-1', ticks: 540, spread: 1.6 },
  swallow: { sprite: 'air-swallow', glide: 'air-swallow-1', ticks: 300, spread: 2.2 },
};

// birds on the wing from one spot to another on the screen, on a long curve (`via` bends it); each
// behind the one before and a little aside, holding its wings still now and then
export function flock(from, to, { kind = 'far', count = 4, every = 1700, start = 0, via } = {}) {
  const { sprite, glide, ticks, spread } = KINDS[kind];
  const middle = via ?? [(from[0] + to[0]) / 2, (from[1] + to[1]) / 2 - 9 * spread];

  return Array.from({ length: count }, (_, i) => ({
    frames: wingBeat(sprite),
    poses: { glide: [glide] },
    period: BEAT[i % BEAT.length],
    phase: i * 19,
    parallax: 0,
    path: {
      kind: 'flight',
      line: [from, middle, to],
      ticks,
      every: Math.max(every, ticks + LATE[LATE.length - 1] * spread),
      start,
      late: LATE[i % LATE.length] * spread * 0.7,
      off: OFF[i % OFF.length] * spread,
      bird: i,
    },
  }));
}

const posesOf = (fly, stand) => ({
  glide: [fly],
  bank: [fly],
  'land-0': [fly],
  'land-1': [fly],
  'stand-0': [stand[0]],
  'stand-1': [stand[1]],
  'stand-2': [stand[0]],
  'stand-3': [stand[1]],
});

const VISITORS = {
  egret: {
    fly: wingBeat('air-egret-fly'),
    stand: frames('dress/egret', 2),
    half: 14,
  },
  // the one on the river's far plane, small as the buffalo beside it
  egretFar: {
    fly: wingBeat('air-egret-mid'),
    stand: frames('air-egret-stand-far', 2),
    half: 9,
  },
  myna: {
    fly: wingBeat('dress/myna-flight'),
    stand: frames('dress/myna', 2),
    half: 7,
  },
};

// one bird that flies in, lands with its feet on `spot`, looks about for a while and flies off
export function visitor(who, [from, [x, foot], to], { stay = 900, every = 2100, start = 0 } = {}) {
  const { fly, stand, half } = VISITORS[who];

  return {
    frames: fly,
    poses: posesOf(fly[0], stand),
    period: 5,
    path: {
      kind: 'visit',
      from,
      spot: [x, foot - half],
      to,
      come: 240,
      stay,
      go: 220,
      every: Math.max(every, stay + 500),
      start,
    },
  };
}

const PERCH = 12;
const SITTING = 48;
const AWAY = 9;
const DIVE = 24;
const RISE = 40;

// where the dive breaks the water: the splash, then a ring
const broke = ([x, water], { every, when }) => [
  {
    frames: frames('splash-s', 5),
    path: { kind: 'once', x, y: water - 4, ticks: 28, every, start: when(0) },
  },
  {
    frames: frames('ring', 4),
    path: { kind: 'once', x, y: water + 2, ticks: 40, every, start: when(8) },
  },
];

// the bird near the road, and the smaller one that fishes on a far plane
const KINGFISHERS = {
  near: {
    sits: [0, 0, 1, 0, 0, 0, 1, 1].map((i) => `dress/kingfisher-${i}`),
    dive: ['dress/kingfisher-dive'],
    fly: frames('air-kingfisher-fly', 2),
    half: 7,
  },
  far: {
    sits: [0, 0, 1, 0, 1, 0, 0, 0].map((i) => `air-kingfisher-far-sit-${i}`),
    dive: ['air-kingfisher-far-dive'],
    fly: frames('air-kingfisher-far-fly', 2),
    half: 5,
  },
};

// a kingfisher on its perch (x, foot) that now and then drops into the water at (x + reach, water),
// splashes, and comes back to the same spot
export function diver(x, foot, { water, reach = 22, start = 0, plane = 'near' }) {
  const { sits, dive, fly, half } = KINGFISHERS[plane];
  const every = (SITTING + AWAY) * PERCH;
  const off = SITTING * PERCH;
  const at = (ticks) => (((start - ticks) % every) + every) % every;
  const home = [x, foot - half];
  const into = [x + reach, water - 2];
  const cross = (names, [from, to], ticks, when) => ({
    frames: names,
    period: 3,
    path: { kind: 'cross', from, to, ticks, every, start: at(when) },
  });

  return {
    perch: {
      frames: [...sits.flatMap((name) => held(name, 6)), ...held('air-off', AWAY)],
      period: PERCH,
      phase: start,
      x,
      foot,
    },
    movers: [
      cross(dive, [home, into], DIVE, off),
      ...broke([into[0], water], { every, when: (later) => at(off + DIVE + later) }),
      cross(fly, [into, home], RISE, off + DIVE + 30),
    ],
  };
}
