import { PLATFORM_SPRITES } from '../../../src/data/platform-sprites.js';
import { beltLength } from '../../../src/data/conveyors.js';
import { wavesFromText, wavesToText } from './waves-text.js';

const PLATFORM_HEIGHT = 6;

// the hazards' footprints on the road, near enough to pick and place them: half their width, and
// how tall they stand
const ROAD_PROPS = {
  keg: ['Keg', 9, 18],
  tree: ['Tree', 8, 64],
  campfire: ['Campfire', 11, 12],
  hammer: ['Hammer', 22, 40],
  'spike-trap': ['Spike trap', 15, 8],
  boulder: ['Boulder', 16, 32],
  quicksand: ['Quicksand', 25, 4],
  vent: ['Vent', 12, 6],
  slab: ['Slab', 36, 6],
  tower: ['Tower', 18, 80],
  nest: ['Nest', 10, 20],
};

const standing = (halfWidth, height) => (item, floorAt) => ({
  x: item.x - halfWidth,
  y: floorAt(item.x) - height,
  width: halfWidth * 2,
  height,
});

const roadProps = Object.fromEntries(
  Object.entries(ROAD_PROPS).map(([kind, [name, halfWidth, height]]) => [
    kind,
    { name, layer: 'props', box: standing(halfWidth, height) },
  ]),
);

const platform = {
  name: 'Platform',
  layer: 'props',
  lift: 'rise',

  box: (item, floorAt) => ({
    x: item.x,
    y: floorAt(item.x) - item.props.rise,
    width: item.props.width,
    height: PLATFORM_HEIGHT,
  }),

  fields: [
    { key: 'width', label: 'Width', type: 'number' },
    { key: 'rise', label: 'Rise', type: 'number' },
    { key: 'material', label: 'Deck', type: 'select', options: Object.keys(PLATFORM_SPRITES) },
  ],
  create: () => ({ props: { width: 80, rise: 30, material: 'planks' } }),
};

// the furnace's mouth stands at x, its belt running `segments` long into it
const conveyor = {
  name: 'Conveyor',
  layer: 'props',

  box: (item, floorAt) => {
    const length = beltLength(item.props.segments);
    const left = item.props.direction > 0 ? item.x - length : item.x;

    return { x: left, y: floorAt(item.x) - 8, width: length, height: 8 };
  },

  fields: [
    { key: 'segments', label: 'Segments', type: 'number' },
    { key: 'direction', label: 'Runs', type: 'select', options: ['-1', '1'], fromText: Number },
  ],
  create: () => ({ props: { segments: 2, direction: -1 } }),
};

const zone = {
  name: 'Zone',
  layer: 'zones',

  label: (item, index) => item.props.label ?? `Zone ${index + 1}`,

  fields: [
    { key: 'label', label: 'Label', type: 'text' },
    { key: 'boss', label: 'Boss', type: 'text' },
    { key: 'waves', label: 'Waves', type: 'lines', toText: wavesToText, fromText: wavesFromText },
  ],
  create: () => ({ width: 768, props: { waves: [{ kinds: ['grunt', 'grunt'] }] } }),
};

const moat = { name: 'Moat', layer: 'water', create: () => ({ width: 44 }) };

export const MAP_KINDS = { zone, moat, platform, conveyor, ...roadProps };
