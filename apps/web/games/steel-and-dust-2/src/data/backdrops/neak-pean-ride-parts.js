// the layers both rides are built of: things that play on their walls as they scroll by
const frames = (name, count) => Array.from({ length: count }, (_, i) => `ride/np-${name}-${i}`);

export const playing = (name, { count = 4, ...look }) => ({
  name: `ride/np-${name}-0`,
  frames: frames(name, count),
  period: 8,
  ...look,
});

export const passing = (name, x, from) => ({
  name: `ride/np-${name}`,
  x,
  from,
  parallax: 1.3,
  front: true,
});

// four rows further down in every look, so the threads are seen to run
const RUNNING = { count: 16, period: 2, wet: 'pours' };

// a candle's flame and its light, on wax painted into the wall
export const flame = (x, from, look) => playing('flame', { x, from, lights: [[2, 2]], ...look });

export const drownedFlame = (x, row, look) => [
  playing('flame', { x: x - 2, row, wet: 'burns', lights: [[2, 2]], ...look }),
  {
    name: 'ride/np-hiss-0',
    frames: [0, 1, 2, 3, 4, 5].map((frame) => `ride/np-hiss-${frame}`),
    x: x - 11,
    row,
    line: 34,
    wet: 'hisses',
    front: true,
  },
];

// what bends over a slot's sill, so no fall begins on a level row
const lip = (x, row, look) =>
  playing('pour-lip', { x: x - 5, row: row - 1, count: 2, period: 11, wet: 'burns', ...look });

// a fall that runs down to the water however far that has come, over the zone left below as well, from
// the tick it `bursts`
export const pour = (x, row, bursts) => [
  playing('pour', { x: x - 5, row, bursts, ...RUNNING, join: true }),
  playing('spatter', {
    x: x - 13,
    row,
    bursts,
    line: 9,
    period: 5,
    wet: 'lands',
    front: true,
  }),
  lip(x, row, { join: true }),
];

// a carrier's looks one after another, so its flame flickers: `stages` gives each light it goes
// through, from what share of the ride on and in how many looks
export const flicker = (stages) =>
  stages.flatMap(([name, from, looks], stage) => {
    const [, to] = stages[stage + 1] ?? [null, 1];

    return Array.from({ length: looks }, (_, i) => ({
      at: from + ((to - from) * i) / looks,
      name: `ride/np-${name}-${i % 4}`,
    }));
  });
