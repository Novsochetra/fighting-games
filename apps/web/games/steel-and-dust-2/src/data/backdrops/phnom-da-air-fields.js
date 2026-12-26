import {
  FIELDS_FIRE_PICTURES,
  FIELDS_LIGHTS,
} from '../missions/specs/21-phnom-da-fields-lights.js';
import { gridOf } from '../missions/specs/21-phnom-da-grid.js';
import {
  IN_FRONT,
  LIFE_PICTURES,
  NEAR_SWIMMERS,
  SWALLOWS,
  SWIMMERS,
} from './phnom-da-life-fields.js';
import { DAY_ON_ROAD, DAY_ON_WATER, DAY_PICTURES, SHAFTS_OF_DAY } from './phnom-da-day-fields.js';
import { FRONT_PICTURES, FRONT_PLANTS } from './phnom-da-front-fields.js';
import { LEDGES } from './phnom-da-rice-fields.js';
import { ON_WATER, SHADE_PICTURES, UNDER } from './phnom-da-shade-fields.js';
import { FLOCK } from './phnom-da-flock.js';

const { at } = gridOf(4);

const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

const fallOf = (width) => `dress/fields-fall-${width}-0`;
const lipOf = (width) => `dress/fields-lip-${width}`;
const foamOf = (width) => four(`dress/fields-foam-${width}`);

// water over an edge at `y`, down to the flood wherever it has risen to, or to a floor (`to`): silt
// brown as the flood it feeds, its foot a froth, a low mist and rings going out on the water
const pour = (width, x, y, to) => ({
  frames: [fallOf(width)],
  x,
  y,
  phase: x * 3,
  fall: {
    speed: 2.4,
    ...(to && { to }),
    lip: { frames: [lipOf(width)], sink: 8 },
    foam: { frames: foamOf(width), period: 6, sink: 4 },
  },
});

// what the gate lets on to the channel's bed goes on over the bed's edge, a thin sheet of it, till the
// flood has risen over the edge
const SHEET = {
  frames: [fallOf(20)],
  x: at(42),
  y: 180,
  fall: { speed: 2.4, foam: { frames: foamOf(16), period: 6, sink: 4 } },
};

// the fields let go their water through the old sluice: by its arch, and under its gate, whose water
// lands at the back of the channel's bed, behind whoever wades through it; and through the culvert in
// the canal's levee, over its sill
const CULVERT = at(77) + 4;
const POURS = [
  pour(32, at(38) - 2, 160),
  pour(24, at(42), 147, 178),
  SHEET,
  pour(16, CULVERT, 177),
  { frames: four('dress/fields-run'), x: CULVERT, y: 175, period: 7 },
];
const FALL_PICTURES = [
  fallOf(20),
  ...four('dress/fields-run'),
  ...[16, 24, 32].flatMap((width) => [fallOf(width), lipOf(width), ...foamOf(width)]),
];

const rainOver = (from, to, share) => [
  {
    kind: 'rainSpan',
    plane: 'back',
    from,
    to,
    count: Math.round(60 * share),
    speed: 3,
    length: 9,
    drift: 0.5,
    lean: 1,
    feather: 200,
  },
  {
    kind: 'rainSpan',
    plane: 'front',
    from,
    to,
    count: Math.round(64 * share),
    speed: 4,
    length: 12,
    drift: 1.2,
    lean: 1,
    feather: 200,
  },
  { kind: 'rainSplashes', plane: 'front', from, to, count: Math.round(14 * share) },
];

// a grey hour before the storm: still water let go by its dikes, and the first drops over the levee
export const FIELDS_AIR = {
  fx: [
    ...LIFE_PICTURES,
    ...FIELDS_FIRE_PICTURES,
    ...FALL_PICTURES,
    ...SHADE_PICTURES,
    ...FRONT_PICTURES,
    ...DAY_PICTURES,
  ],
  ambient: [
    { kind: 'mist', plane: 'back', y: 150, height: 14, drift: 0.3, strength: 0.4 },
    { ...FLOCK, period: 2600, y: 62 },
    SHAFTS_OF_DAY,
    SWALLOWS,
    UNDER,
    // the rick comes to a point: its raider stands up behind it, his straw falls before it
    { kind: 'hideTell', plane: 'back', part: 'man' },
    ...DAY_ON_ROAD,
    { kind: 'loops', plane: 'road', loops: POURS },
    { kind: 'swimmers', plane: 'road', part: 'body', swimmers: SWIMMERS },
    ON_WATER,
    { kind: 'swimmers', plane: 'front', part: 'wake', swimmers: SWIMMERS },
    ...DAY_ON_WATER,
    { kind: 'loops', plane: 'front', loops: LEDGES },
    { kind: 'swimmers', plane: 'front', swimmers: NEAR_SWIMMERS },
    { kind: 'loops', plane: 'front', loops: IN_FRONT },
    ...FIELDS_LIGHTS,
    {
      kind: 'trickle',
      plane: 'front',
      drift: 1,
      drops: true,
      emitters: [
        { x: at(6) + 5, y: 172, fall: 18 },
        { x: at(12) + 9, y: 158, fall: 24 },
        { x: at(31), y: 156, fall: 24 },
        { x: at(54) + 12, y: 147, fall: 40 },
        { x: at(59) + 2, y: 158, fall: 16 },
        { x: at(71) - 4, y: 129, fall: 22 },
        { x: at(71) + 7, y: 131, fall: 20 },
      ],
    },
    { kind: 'leaves', plane: 'front', count: 9, drift: 1, wind: 0.9, shapes: true },
    ...rainOver(620, 1302, 0.26),
    // rings of the first drops on the open water, before a shower can be seen
    { kind: 'rainSplashes', plane: 'front', from: 700, to: 1302, count: 16 },
    { kind: 'hideTell', plane: 'front', part: 'straw' },
    FRONT_PLANTS,
  ],
};
