import { frames, held } from './phnom-banan-air-kit.js';

// a small fall painted whole, lip and foam with it, `mid` or `slim`: x its middle, its foam's foot on `foot`
export const paintedFall = (x, foot, { size, phase = 0 }) => ({
  frames: frames(`pb-fall-${size}`, 4),
  period: 7,
  phase,
  x,
  foot,
});

const BEAT = 8;
const SWELL = [6, 5, 3, 2];
const RING_TICKS = 28;

// the drop let go at `release`: it falls, breaks and rings
function dropped(x, [top, floor], { every, start, parallax, release }) {
  const ticks = Math.round(Math.sqrt((floor - top) * 3.2));
  const landing = release + ticks;
  const at = (later) => (((start - later) % every) + every) % every;
  const once = (names, y, [lasts, later]) => ({
    frames: names,
    parallax,
    path: { kind: 'once', x, y, ticks: lasts, every, start: at(later) },
  });

  return [
    {
      frames: ['air-drop'],
      parallax,
      path: {
        kind: 'leap',
        from: [x, top + 3],
        to: [x, floor],
        height: (floor - top) / 4,
        ticks,
        every,
        start: at(release),
      },
    },
    once(frames('air-plip', 3), floor - 1, [12, landing]),
    once(frames('air-ripple', 4), floor, [RING_TICKS, landing + 4]),
  ];
}

// a drop that swells on the rock at (x, top), falls to the row `floor` and rings there, once every
// `every` ticks (a multiple of 8)
export function drip(x, rows, { every = 240, start = 0, parallax = 1 } = {}) {
  const swelling = SWELL.flatMap((times, i) => held(`air-bead-${i}`, times));
  const empty = held('air-off', every / BEAT - swelling.length);

  return {
    bead: {
      frames: [...swelling, ...empty],
      period: BEAT,
      phase: start,
      x,
      y: rows[0],
      parallax,
    },
    movers: dropped(x, rows, { every, start, parallax, release: swelling.length * BEAT }),
  };
}

// several drips at once, as the loops and movers an air plays
export function drips(list) {
  const made = list.map(([x, rows, options]) => drip(x, rows, options));

  return { beads: made.map(({ bead }) => bead), drops: made.flatMap(({ movers: own }) => own) };
}

const BESIDE = 9;

// a fish leaps out of the water on row `water` and drops back `span` further on, with its splash at
// both ends; where its arc is not all open water it stays down (np-open-water.js)
export function leaper(x, water, { every = 480, start = 0, span = 26, height = 22 } = {}) {
  const ticks = 40;
  const splash = (at, when) => ({
    frames: frames('splash-s', 5),
    path: { kind: 'once', x: at, y: water - 4, ticks: 26, every, start: when },
  });
  const open = {
    from: Math.min(x, x + span) - BESIDE,
    to: Math.max(x, x + span) + BESIDE,
    line: water,
    height: height + BESIDE,
  };
  const fish = {
    frames: frames('air-leap', 4),
    path: {
      kind: 'leap',
      from: [x, water - 4],
      to: [x + span, water - 4],
      height,
      ticks,
      every,
      start,
    },
  };

  return [
    fish,
    splash(x, start),
    splash(x + span, start - ticks),
    {
      frames: frames('ring', 4),
      path: { kind: 'once', x: x + span, y: water, ticks: 40, every, start: start - ticks - 8 },
    },
  ].map((mover) => ({ ...mover, open }));
}
