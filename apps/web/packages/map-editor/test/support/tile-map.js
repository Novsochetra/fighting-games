export const TILE_KIT = {
  id: 'tiles-test',
  layers: {
    ground: { type: 'tiles' },
    props: { type: 'objects', kinds: ['crate'] },
  },
  world: { height: 64, baseline: 64 },
  screen: { width: 96, height: 64 },
  tiles: { 1: { name: 'Grass', color: 'grass' }, 2: { name: 'Stone', color: 'stone' } },
  depth: { lanes: 3 },
  kinds: { crate: { layer: 'props' } },
  playAddress: () => '',
};

export function tileMap() {
  return {
    format: 'arcade-map',
    version: 1,
    kit: 'tiles-test',
    name: 'Tiles',
    layers: [
      {
        id: 'ground',
        type: 'tiles',
        tileSize: 16,
        columns: 6,
        rows: 4,
        data: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
      },
      { id: 'props', type: 'objects', items: [{ kind: 'crate', x: 40, depth: 1 }] },
    ],
  };
}
