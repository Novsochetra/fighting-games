const framesOf = (name, order, folder = 'moat') => order.map((i) => `${folder}/${name}-${i}`);
const playing = (name, order, period, folder = 'moat') => ({
  ...{ file: `${folder}/${name}-0`, frames: framesOf(name, order, folder), period },
});

const STANDING = {
  // its foot behind the terrace, so that it is seen whole under the counters
  'water-gate': { file: 'moat/water-gate' },
  // the galleries' last tower, and the oil cups on the block before its closed door: their light is in the air of both zones
  'last-tower': { file: 'gallery/last-tower' },
  'cups-three': playing('cups-three', [0, 1, 2], 7, 'gallery'),
  'step-lamp': playing('step-lamp', [0, 1, 2], 7, 'gallery'),
  // over the kit's ground, whose cells cut the stones at every rise: the road with the gate's terrace and the near quay, and the
  // far quay up to the court's terrace
  'near-road': { file: 'moat/near-road', anchor: 'left' },
  'far-quay': { file: 'moat/far-quay-painted', anchor: 'left' },
};

const IN_THE_WATER = {
  // seen through the drain's mouth: the near water under the terrace, and the strokes of it still running out
  'drain-water': { file: 'moat/drain-dusk' },
  'drain-flow': playing('drain-dusk-flow', [0, 1, 2, 3, 4, 5], 10),
  // the causeway's last post, with its likeness under it, which rocks on the water
  'stump-painted': playing('stump-painted', [0, 1, 2, 3], 26),
};

const ALIVE = {
  // the one that has not flown, until somebody comes. It never sits as the one on the quay does (`FLOCK`), whoever starts there
  heron: {
    file: 'fx/heron-dusk-0',
    frames: framesOf('heron-dusk', [1, 1, 0, 1, 2, 3, 4, 3, 2], 'fx'),
    period: 5,
    bolts: { near: 74, rests: 4, restPeriod: 46, wings: 4, speed: 1.9, rise: 0.9 },
  },
};

export const MOAT_DRESS = { ...STANDING, ...IN_THE_WATER, ...ALIVE };
