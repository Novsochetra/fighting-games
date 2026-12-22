const still = (file) => ({ file: `dress/${file}`, live: true });
const inOrder = (name, order, period) => {
  const frames = order.map((frame) => `dress/${name}-${frame}`);

  return { file: frames[0], frames, period };
};
const played = (...picture) => ({ ...inOrder(...picture), sink: 2 });

// the water's own pictures, which lie on their row as they are
const flowing = (name, count, period) => inOrder(name, [...Array(count).keys()], period);

// a zone's tiles are laid from the middle of the road before it, and what stands still is laid with
// them: on the levee's head, further back than that, the canal's pieces are drawn on their own
export const PHNOM_DA_CANAL_DRESS = {
  'levee-culvert': still('culvert'),
  'levee-roots': still('roots-1'),
  'levee-roots-thin': still('roots-2'),
  'canal-baskets': { sink: 2 },
  'canal-cart-wheel': { sink: 3, live: true },
  // each stands in the canal with its own picture in the water under it
  'canal-gate': { live: true },
  'canal-gate-wash': flowing('canal-gate-wash', 6, 5),
  'canal-silt-run': flowing('canal-silt-run', 4, 24),
  'canal-stub': { live: true },
  'canal-jetty': { live: true },
  // the fig gives in the gusts and comes back
  'canal-fig': inOrder('canal-fig', [0, 1, 1, 2, 1, 1, 0, 0, 1, 2, 2, 1, 0, 0], 11),
  'canal-snag': { live: true },
  // it dries itself on its branch till the ferry is under it, and leaves
  'canal-cormorant': {
    ...played('canal-cormorant', [0, 1, 0, 2, 3, 4], 5),
    bolts: { rests: 4, restPeriod: 38, wings: 2, near: 62, speed: 2.4, rise: 1.1 },
  },
  // it holds its wings out to the wind till somebody is close
  'canal-drying': {
    ...played('canal-drying', [0, 1, 0, 2, 3, 4], 5),
    bolts: { rests: 4, restPeriod: 34, wings: 2, near: 46, speed: 2.4, rise: 1.1 },
  },
  // asleep: two breaths, and an ear that turns
  'canal-cat': played('canal-cat', [0, 0, 1, 1, 0, 0, 1, 1, 0, 2, 0, 0, 1, 1, 0, 0], 14),
  'canal-jar': played('canal-jar', [0, 1, 2, 3], 21),
};

const deck = (name) => [name, { file: `decks/${name}`, walk: 0 }];

export const PHNOM_DA_CANAL_DECKS = Object.fromEntries([
  deck('pdCanalShelter'),
  deck('pdMooringFrame'),
]);
