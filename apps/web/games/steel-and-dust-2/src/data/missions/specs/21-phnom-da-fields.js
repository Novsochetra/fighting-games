import { surfaceIn } from '../ambushes.js';
import { FIELDS_DRESS } from './21-phnom-da-fields-dress.js';
import { BLOCKS, DECKS, GROUND, HOLLOWS } from './21-phnom-da-fields-ground.js';
import { gridOf } from './21-phnom-da-grid.js';
import { HERON_TELL, hide } from './21-phnom-da-tells.js';

const { at, floors } = gridOf(4);

// the egret on the rick looks about and preens till the raider under it leaps
const EGRET = { ...HERON_TELL, sprite: 'fields-egret', period: 260, twitch: 13 };

export const DROWNED_FIELDS = {
  label: 'Drowned Fields',
  scene: 'fields',
  screens: 3,
  tiles: 'pd-fields',
  ambience: {
    frogs: 0.22,
    insects: 0.12,
    wind: 0.2,
    // loudest by the sluice
    water: [
      [300, 0.22],
      [600, 0.5],
      [760, 0.5],
      [960, 0.28],
    ],
    rain: [
      [700, 0],
      [1152, 0.2],
    ],
  },
  ground: floors({ from: 0, to: 1152 }, GROUND),
  moats: [[at(20), at(25), 'air']],
  flood: {
    levels: [-8, 0, 4, 12],
    rushes: [[at(20), at(25), 'right']],
    floats: [
      [at(8) + 6, 'fields-weeds'],
      [at(31) + 4, 'fields-lilies'],
      [at(34) + 12, 'float-coconuts'],
      [at(58), 'fields-canoe', { bob: 1 }],
      // rings round the feet of the stakes that hold the washed-out banks
      [at(25) + 6, 'fields-stakes-rings', { sink: 0 }],
      [at(47) + 5, 'fields-props-rings', { sink: 0 }],
      [at(20) + 9, 'fields-stump-rings', { sink: 0 }],
    ],
  },
  hollows: HOLLOWS,
  materials: [[at(36), at(47), 'pd-sluice']],
  platforms: DECKS,
  blocks: BLOCKS,
  backs: [[at(40), at(46), 72, -32]],
  dress: FIELDS_DRESS,
  covers: [
    [at(18), 'fields-rick', { width: 46, height: 54 }],
    [at(56), 'fields-sacks', { width: 60, height: 40 }],
  ],
  breakables: [
    [at(12) + 10, 'riceRail', 'top'],
    [at(27) - 2, 'riceSacks'],
    [at(43) + 12, 'rainJar'],
    [at(56), 'seedBaskets', 'top'],
    [at(64) + 10, 'sackBasket'],
  ],
  waves: [
    { ...hide(['knife', 'grunt', 'sling'], at(18)), tell: EGRET, at: at(12) },
    { ...surfaceIn(['diver', 'poler', 'sling'], [at(25) + 8, at(27)]), at: at(31) },
    {
      ...surfaceIn(['diver', 'oarsman', 'sling', 'knife'], [at(52) + 2, at(56) + 8, at(67)]),
      at: at(57),
    },
  ],
};
