import { frames, row } from './neak-pean-air-kit.js';

const splashAt = (x, y, { every, start }) => ({
  frames: frames('air-splash', 5),
  path: { kind: 'once', x, y: y - 7, ticks: 25, every, start },
});

// half a leaping fish and its splash, past the two ends of its arc
const BESIDE = 7;

// a fish leaps out of the water on row `water` and drops back `span` further on; where its arc is
// not all open water it stays down (render/scene/ambient/np-open-water.js)
export function leaper(x, water, { every = 480, start = 0, span = 24, height = 20 } = {}) {
  const ticks = 40;
  const fish = {
    frames: ['air-leap-up', 'air-leap-level', 'air-leap-down'],
    path: {
      kind: 'leap',
      from: [x, water],
      to: [x + span, water],
      height,
      ticks,
      every,
      start,
    },
  };
  const open = {
    from: Math.min(x, x + span) - BESIDE,
    to: Math.max(x, x + span) + BESIDE,
    line: water,
    height: height + BESIDE,
  };

  return [
    fish,
    splashAt(x, water, { every, start }),
    splashAt(x + span, water, { every, start: start - ticks }),
    {
      frames: frames('air-ring', 4),
      path: { kind: 'once', x: x + span, y: water, ticks: 36, every, start: start - ticks - 6 },
    },
  ].map((mover) => ({ ...mover, open }));
}

// the water's light thrown on a wall, its top left corner at (x, y), 96 by 56
export const causticWall = (x, y, { parallax = 1, phase = 0, alpha = 1 } = {}) => ({
  frames: frames('air-caustwall', 8),
  period: 9,
  phase,
  x: x + 48,
  y,
  parallax,
  alpha,
  blend: 'lighter',
});

// the same light on the stones of an arch or a ceiling whose underside stands at `rise`, 64 wide: it
// lies over that edge, as under it there is only air
const ARCH_ROWS = 14;

export const causticArch = (x, rise, { phase = 0, alpha = 1 } = {}) => ({
  frames: frames('air-caustarch', 8),
  period: 9,
  phase,
  x: x + 32,
  y: row(rise) - ARCH_ROWS,
  alpha,
  blend: 'lighter',
});
