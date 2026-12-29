import { frames, held } from './phnom-banan-air-kit.js';

// a dragonfly that holds on one spot and darts to the next
export const dragonfly = (spots, { start = 0 } = {}) => ({
  frames: frames('dress/dragonfly', 2),
  period: 2,
  path: { kind: 'hover', spots, stay: 86, dart: 15, start },
});

// a butterfly about (x, y); with `rests` it comes back to sit there, its wings opening and closing
export function butterfly(x, y, { kind = 'cream', reach = [24, 10], start = 0, rests = 0 } = {}) {
  const [open, closed] = frames(`dress/butterfly-${kind}`, 2);

  return {
    frames: [open, closed],
    ...(rests && { poses: { rest: [closed, closed, closed, open, open, closed] } }),
    period: 4,
    path: { kind: 'flit', x, y, reach, pace: 430, start, rests },
  };
}

const LIES_FOR = 460;

const ringOf = ({ to, ticks, every, start }) => ({
  frames: frames('ring', 4),
  path: { kind: 'once', x: to[0], y: to[1] + 2, ticks: 40, every, start: start - ticks },
});

// leaves ('leaf', 'leaf-dry') or frangipani flowers ('petal') coming down between two columns. On
// ground (`lies`) one lies a while where it fell; on water (`floats`, how far it drifts) it rings
export function litter(
  [from, to],
  [top, floor],
  { kind = 'leaf', count = 4, start = 0, lies = false, floats = 0, parallax = 1 } = {},
) {
  return Array.from({ length: count }, (_, i) => {
    const x = from + ((i * 97 + 31) % (to - from));
    const ticks = (floor - top) * (6 + (i % 3));
    const stay = lies || floats ? LIES_FOR : 0;
    const path = {
      kind: 'settle',
      from: [x, top],
      to: [x + 16 - (i % 3) * 12, floor],
      ticks,
      stay,
      every: ticks + stay + 110 + i * 37,
      start: start + i * 193,
      floats,
    };
    const leaf = {
      frames: [0, 1, 2, 1].map((pose) => `air-${kind}-${pose}`),
      poses: { lying: [`air-${kind}-lying`] },
      period: 10 + (i % 4),
      parallax,
      path,
    };

    return floats ? [leaf, ringOf(path)] : [leaf];
  }).flat();
}

const GLOW = ['air-off', 'air-off', 'air-off', 0, 1, 2, 2, 3, 0, 'air-off'].map((pose) =>
  typeof pose === 'number' ? `air-firefly-${pose}` : pose,
);

// fireflies, each wandering its own round and lighting on its own beat
export const fireflies = (
  [left, right],
  [top, foot],
  { count = 8, start = 0, parallax = 1 } = {},
) =>
  Array.from({ length: count }, (_, i) => ({
    frames: GLOW,
    period: 8 + ((i * 3) % 5),
    phase: start + i * 47,
    blend: 'lighter',
    parallax,
    path: {
      kind: 'wander',
      x: left + ((i * 83 + 19) % (right - left)),
      y: top + ((i * 41 + 7) % (foot - top)),
      reach: [12 + (i % 3) * 5, 6 + (i % 2) * 4],
      pace: 620 + i * 71,
      start: i * 211,
    },
  }));

const FLAP = 3;

// one bat across from one spot to another, once every `every` ticks, dipping as it goes
export const bat = (from, to, { every = 900, ticks = 130, start = 0, parallax = 1 } = {}) => ({
  frames: frames('air-bat', 6),
  period: FLAP,
  phase: start % 11,
  parallax,
  path: { kind: 'cross', from, to, ticks, every, start, bob: 7 },
});

const HANG = 16;
const GONE = 30;

// a knot of sleepers at (x, top) that every `every` ticks (a multiple of 16) lets go and scatters,
// each its own way (`ways`, offsets from the knot), and settles back after
export function burst(x, top, { every = 960, start = 0, ways, parallax = 1 } = {}) {
  const asleep = [0, 0, 1, 0, 0, 2, 0, 1].map((i) => `dress/bat-cluster-${i}`);
  const count = every / HANG;
  const hanging = Array.from({ length: count - GONE }, (_, i) => asleep[i % asleep.length]);
  const leave = (count - GONE) * HANG;
  const at = (ticks) => (((start - ticks) % every) + every) % every;

  return {
    cluster: {
      frames: [...hanging, ...held('air-off', GONE)],
      period: HANG,
      phase: start,
      x,
      y: top,
      parallax,
    },
    movers: ways.map(([across, down], i) => ({
      frames: frames('air-bat', 6),
      period: FLAP,
      phase: i * 2,
      parallax,
      path: {
        kind: 'cross',
        from: [x + (i - 2) * 4, top + 7],
        to: [x + across, top + down],
        ticks: 100 + i * 14,
        every,
        start: at(leave + i * 5),
        bob: 6 + (i % 3) * 3,
      },
    })),
  };
}

// a boat that glides across the screen for ever at its own pace, `cycle` px before it comes again
export const boat = (name, row, { speed = 0.06, x = 0, parallax = 0.08, cycle = 900 } = {}) => ({
  frames: [`air-boat-${name}`],
  parallax,
  flip: speed < 0,
  path: { kind: 'stream', x, y: row, speed, cycle, width: 48 },
});
