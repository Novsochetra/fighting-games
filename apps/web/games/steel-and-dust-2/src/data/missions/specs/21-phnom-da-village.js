import { surfaceIn } from '../ambushes.js';
import { gridOf } from './21-phnom-da-grid.js';
import { HERON_TELL, hide } from './21-phnom-da-tells.js';
import { VILLAGE_DECKS } from './21-phnom-da-village-decks.js';
import { VILLAGE_DRESS } from './21-phnom-da-village-dress.js';

const { at, floors } = gridOf(12);

// a dove on the tallest of the market's jars, another beside it on the lid of the next (its dress)
const DOVE_TELL = {
  ...HERON_TELL,
  sprite: 'dove-watch',
  period: 170,
  twitch: 13,
  flush: 'dove-flight',
  flushTicks: 4,
  flushRise: 1.9,
};

export const STILT_VILLAGE = {
  label: 'Stilt Village',
  scene: 'village',
  screens: 3,
  tiles: 'pd-village',
  ambience: {
    rain: 0.8,
    water: 0.35,
    thunder: 1500,
    wind: 0.3,
    calls: { creak: 11 },
  },
  ground: floors({ from: 0, to: 1152 }, [
    [-2, 8],
    [-1, 16],
    [3, 32],
    [7, 48],
    [8, 64],
    [23, 48],
    [33, 56],
    [34, 64],
    [39, 32],
    [47, 48],
    [48, 64],
    [56, 80],
    [63, 72],
    [63.5, 64],
    [64, 56],
    [64.5, 48],
    [65, 40],
    [65.5, 32],
    [70, 48],
  ]),
  gullies: [
    [at(19), at(23), 'air'],
    [at(42), at(45), 'air'],
  ],
  flood: {
    // the last one is where the hill's own water begins, so the bridge crosses one level
    levels: [-8, 0, 4, 8],
    floats: [
      [at(19) + 30, 'ducklings'],
      [at(21) + 9, 'duck'],
      [at(36) + 14, 'float-boat', { bob: 1 }],
      [826, 'loot-boat', { bob: 1 }],
      [at(66), 'float-boat', { bob: 1 }],
    ],
  },
  hollows: VILLAGE_DECKS,
  platforms: [
    { at: 150, width: 80, top: 112, kind: 'pdAwning80' },
    { at: at(19) - 14, width: 48, top: 96, kind: 'pdWalkwayEnd' },
    { at: at(20), width: 34, top: 40, kind: 'pdDuckHouse' },
    { at: at(23), width: 160, top: 112, kind: 'pdLongRoof', roof: true },
    { at: at(42), width: 48, top: 0, floats: 8, sinks: 45, kind: 'pdBambooRaft' },
    { at: at(49), width: 64, top: 112, kind: 'pdWalk64' },
    { at: 1022, width: 40, top: 112, kind: 'pdHoistStage' },
  ],
  covers: [
    [at(15) + 2, 'hide-jars-wet', { width: 50, height: 38 }],
    [879, 'barricade', { width: 48, height: 24 }],
  ],
  breakables: [
    [104, 'sack'],
    [at(20) - 4, 'jar', 'top'],
    [831, 'basket'],
    [812, 'crate', 'top'],
    [1042, 'sack', 'top'],
  ],
  dress: VILLAGE_DRESS,
  waves: [
    { ...hide(['knife', 'scrapper', 'sling'], at(15) + 2), tell: DOVE_TELL, at: at(11) },
    { ...surfaceIn(['diver', 'oarsman', 'diver', 'knife'], [454, 501]), at: at(24) },
    { kinds: ['assassin', 'poler', 'bomber', 'knife'], at: at(51) },
  ],
};
