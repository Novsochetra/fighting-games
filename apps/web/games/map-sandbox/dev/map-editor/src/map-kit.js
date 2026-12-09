import { DEPTH_LANES, FLAG_HEIGHT, FLOOR_Y, VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { mapRules } from './map-rules.js';

const COIN_BOX = 8;

const MAP_KINDS = {
  coin: {
    layer: 'props',
    name: 'Coin',

    box: (item) => ({
      x: item.x - COIN_BOX / 2,
      y: item.y - COIN_BOX / 2,
      width: COIN_BOX,
      height: COIN_BOX,
    }),

    create: () => ({ y: VIEW_HEIGHT / 2 }),
  },
  flag: {
    layer: 'props',
    name: 'Flag',
    box: (item) => ({ x: item.x, y: FLOOR_Y - FLAG_HEIGHT, width: 16, height: FLAG_HEIGHT }),
  },
  bush: { layer: 'props', name: 'Bush' },
  tree: { layer: 'props', name: 'Tree' },
};

const TILES = { 1: { name: 'Grass', color: 'grass' }, 2: { name: 'Stone', color: 'stone' } };

const playAddress = ({ index }, x) => `../../index.html?map-start=${index}:${x}`;

export const MAP_KIT = {
  ...mapRules({ tiles: TILES, lanes: DEPTH_LANES }),
  world: { height: VIEW_HEIGHT, baseline: VIEW_HEIGHT },
  screen: { width: VIEW_WIDTH, height: VIEW_HEIGHT },
  tiles: TILES,
  depth: { lanes: DEPTH_LANES, kinds: ['bush', 'tree'] },
  kinds: MAP_KINDS,
  playAddress,
  mapId: ({ index }) => index,
};
