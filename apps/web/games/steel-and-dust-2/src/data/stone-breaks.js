// what a stone that breaks leaves, each chunk [its picture's row, where it is in the whole (across, and its foot under
// the top), how fast it goes across and up, how it turns]; one that goes `off` the edge falls into the water before it, one
// comes to lie so many rows `over` the floor on the others, and each lies on the side of its picture's turn `lies`
const chunk = ([look, dx, foot, vx, lift, turns], more) => ({
  ...{ look, dx, foot, vx, lift, turns, off: false, over: 0, lies: 0 },
  ...more,
});
const OFF = { off: true };

// a stretch of roof 48 wide and 33 deep, falling: its stones lie in a long low heap
const ROOF_CHUNKS = [
  chunk([2, -16, 13, 0.16, 0.3, -3]),
  chunk([1, 0, 15, -0.1, 0, 2]),
  chunk([3, 17, 12, 0.24, 0.6, 5], OFF),
  chunk([0, -14, 28, -0.22, 0, 1]),
  chunk([4, 3, 24, 0.5, 0.2, -4], OFF),
  chunk([2, 16, 28, 0.34, 0, -2], OFF),
  chunk([5, -4, 33, -0.55, 0.2, 5]),
  chunk([6, 10, 33, 0.9, 0.5, 6], OFF),
  chunk([6, -22, 33, -0.3, 0.4, -6]),
  chunk([7, 21, 20, 1.2, 1, 8], OFF),
  chunk([7, -20, 16, -1.3, 1.1, -8]),
];

// the other one's heap is short and high, one stone on two others: were they the same, they would lie on both sides of the
// split as twins
const ROOF_CHUNKS_B = [
  chunk([0, -6, 15, 0.1, 0, -2], { lies: 4 }),
  chunk([4, 15, 28, 0.06, 0, -1]),
  chunk([2, 4, 13, 0.14, 0.3, 3], { over: 11, lies: 4 }),
  chunk([1, -17, 12, -0.24, 0.6, -5], OFF),
  chunk([5, -3, 24, -0.5, 0.2, 4], OFF),
  chunk([3, -16, 28, -0.34, 0, 2], OFF),
  chunk([6, -17, 33, -0.9, 0.5, -6], OFF),
  chunk([7, -21, 20, -1.2, 1, -8], OFF),
  chunk([7, 20, 16, 0.8, 1.1, 8]),
];

// the roofs that break, by the look of their planks: each throws its great stones away from the light between the two
export const ROOF_BREAKS = { slab: ROOF_CHUNKS, slabB: ROOF_CHUNKS_B };

// the length of the band that kept a hole shut, 32 wide and 16 deep, as it strikes the floor: a piece of it with its carving
// comes to lie long side down over the stones of its core, its raised end on two of them, clear of the jars on both sides
export const PLUG_CHUNKS = [
  chunk([2, -5, 0, -0.33, 1.6, -4], { lies: 3 }),
  chunk([6, 5, -8, 0.2, 2.4, 5], { lies: 4 }),
  chunk([8, 0, 0, -0.04, 1.1, 2], { over: 2 }),
  chunk([5, -4, -4, -0.36, 2.2, -6]),
  chunk([7, 4, -5, 0.2, 2.5, 9]),
];

// what each stone that comes down with him through the gate's roof leaves on the galleries' floor, by its `leaves`, and
// the dust it strikes out of it, the smallest none: they lie there for as long as he is in the hall
export const STREWN = {
  coping: {
    dust: 'stone-burst',
    chunks: [
      chunk([2, 6, -4, 0.5, 1.5, 3]),
      chunk([5, -8, -10, -0.7, 2.2, -5]),
      chunk([7, 12, -3, 1.4, 1.9, 7]),
    ],
  },
  petal: {
    dust: 'stone-burst',
    chunks: [chunk([3, -4, -4, -0.5, 1.4, -3]), chunk([7, 6, -8, 0.8, 1.9, 5])],
  },
  tile: {
    dust: 'stone-burst',
    chunks: [chunk([4, 3, -4, 0.4, 1.4, 3]), chunk([7, -5, -7, -0.9, 1.8, -5])],
  },
  shard: { dust: 'dust-ring', chunks: [chunk([6, -3, -4, -0.6, 1.5, 4])] },
  crumb: { chunks: [chunk([7, 0, -4, 0.4, 1.4, 5])] },
};
