import { frames } from './neak-pean-air-kit.js';

export const dragonfly = (spots, { kind = 'blue', start = 0 } = {}) => ({
  frames: frames(`air-dragonfly-${kind}`, 3),
  period: 2,
  path: { kind: 'hover', spots, stay: 80, dart: 16, start },
});

// a 'gold' or 'white' butterfly about (x, y). On the `road` plane it goes behind the fighters
export function butterfly(x, y, { kind = 'gold', reach = [22, 9], start = 0 } = {}) {
  const [open, half, closed] = frames(`air-butterfly-${kind}`, 3);

  return {
    frames: [open, half, closed, half],
    period: 4,
    path: { kind: 'flit', x, y, reach, pace: 420, start },
  };
}

const LIES_FOR = 420;
const RING_TICKS = 36;

const ringOf = ({ to, ticks, every, start }) => ({
  frames: frames('air-ring', 4),
  path: { kind: 'once', x: to[0], y: to[1], ticks: RING_TICKS, every, start: start - ticks },
});

const picturesOf = (kind) =>
  kind === 'petal'
    ? {
        frames: [0, 1, 2, 1].map((pose) => `air-petal-${pose}`),
        poses: { lying: ['air-petal-lying'] },
      }
    : { frames: frames(`air-${kind}`, 6), poses: { lying: [`air-${kind}-5`] } };

const TURN = 12;

// leaves near one another turn at one pace, each from another picture on, so that no two look alike
const turnedBy = ({ frames: { length }, kind, count, start }, i) =>
  TURN * (i * Math.floor(length / count) + Math.floor(start / 30) + (kind === 'turn-dry' ? 1 : 0));

// olive leaves ('turn-fig'), straw ones ('turn-dry') or cream petals ('petal') coming down between two
// columns: few of them, as each is large enough to be seen turning. On water (`floats`, how far it
// drifts, + to the right) one makes a ring and is carried on; elsewhere it goes at the row `floor`
export function litter(
  [from, to],
  [top, floor],
  { kind = 'turn-fig', count = 2, start = 0, floats = 0 } = {},
) {
  const pictures = picturesOf(kind);

  return Array.from({ length: count }, (_, i) => {
    const x = from + ((i * 97 + 31) % (to - from));
    const ticks = (floor - top) * (6 + (i % 3));
    const stay = floats ? LIES_FOR : 0;
    const path = {
      kind: 'settle',
      from: [x, top],
      to: [x + 14 - (i % 3) * 11, floor],
      ticks,
      stay,
      every: ticks + stay + 90,
      start: start + i * 173,
      floats,
    };
    const leaf = {
      ...pictures,
      period: TURN,
      phase: turnedBy({ ...pictures, kind, count, start }, i),
      path,
    };

    return floats ? [leaf, ringOf(path)] : [leaf];
  }).flat();
}
