import { itemsOf, layerOf } from '../../../../packages/map/src/map-layers.js';
import { heroAt } from './hero.js';

const SCENERY = ['bush', 'tree'];

const NO_IO = { markDeath() {} };

export function createWorld(map, { index = 0, startX, io = {} } = {}) {
  const tiles = layerOf(map, 'ground');
  const props = itemsOf(map, 'props');
  const start = startX ?? map.properties.start;

  return {
    index,
    tiles,
    start,
    hero: heroAt(tiles, start),
    coins: props.filter((item) => item.kind === 'coin').map((coin) => ({ ...coin, taken: false })),
    flag: props.find((item) => item.kind === 'flag') ?? null,
    scenery: props.filter((item) => SCENERY.includes(item.kind)),
    camera: 0,
    deaths: 0,
    cleared: false,
    io: { ...NO_IO, ...io },
  };
}
