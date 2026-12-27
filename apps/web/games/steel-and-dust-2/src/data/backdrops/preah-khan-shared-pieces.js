// what more than one file of the road names: the hoist he strikes in the galleries with what it lifts, and the signs of a raider
// in hiding

const CRANE = {
  'hoist-loaded': { file: 'gallery/hoist-loaded' },
  'hoist-empty': { file: 'gallery/hoist-empty' },
  'crane-lintel': { file: 'gallery/crane-lintel' },
  'crane-lintel-wet': { file: 'gallery/crane-lintel-wet' },
};

// over a cover that hides a raider, and what leaves it as he gathers himself: a hop, then four beats
const TELLS = {
  'tell-machete': {
    file: 'road/tell-machete-0',
    frames: ['road/tell-machete-0', 'road/tell-machete-1'],
    period: 10,
    // cut out of the Vine Raider's own sheet, as fine as he is
    density: 2,
  },
  'myna-flight': {
    file: 'road/myna-0',
    frames: [0, 1, 2, 3, 2, 1, 2, 3, 2, 1].map((i) => `road/myna-${i}`),
    period: 6,
  },
};

export const SHARED_DRESS = { ...CRANE, ...TELLS };
