import { ROAD_LIFE } from './preah-khan-road-pieces-life.js';
import { ROAD_GROUND_PIECES } from './preah-khan-road-pieces-ground.js';

const COVERS = {
  // its earth lies on the lower steps too
  'hide-mound': { file: 'road/painted-mound', sink: 16 },
  'hide-oxcart': { file: 'road/painted-oxcart', sink: 1 },
  // the raiders' firewood
  'hide-crates': { file: 'road/painted-firewood' },
};

const GROWN = {
  'bare-tree': { file: 'road/bare-tree', sink: 2 },
  'red-leaves': {
    ...{ file: 'road/red-leaves-0', period: 19 },
    frames: [0, 1, 2, 3].map((i) => `road/red-leaves-${i}`),
  },
  // dry straw at noon: the tuft of the outer wall's own road
  'road-tuft': {
    ...{ file: 'wall/painted-tuft-0', sink: 1, wind: true, period: 41 },
    frames: [0, 1, 2, 3].map((i) => `wall/painted-tuft-${i}`),
  },
  // before the white tree's foot, whose trunk is painted with a level end
  'tree-foot-grass': {
    ...{ file: 'road/painted-grass-0', sink: 2, wind: true, period: 37 },
    frames: [0, 1, 2, 3].map((i) => `road/painted-grass-${i}`),
  },
};

export const ROAD_DRESS = { ...ROAD_GROUND_PIECES, ...COVERS, ...GROWN, ...ROAD_LIFE };

// `walk` is the picture's row the feet stand on
export const ROAD_DECKS = {
  pkTrestle96: { file: 'road/painted-trestle-96', walk: 0 },
  pkTrestle48: { file: 'road/painted-trestle-48', walk: 0 },
};
