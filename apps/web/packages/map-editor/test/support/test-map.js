export const KIT = {
  id: 'test',
  layers: {
    zones: { type: 'regions', kinds: ['zone'] },
    ground: { type: 'ground' },
    props: { type: 'objects', kinds: ['rock', 'deck'] },
  },
  world: { height: 200, baseline: 180 },
  screen: { width: 320, height: 200 },
  kinds: {
    zone: { layer: 'zones', create: () => ({ width: 320 }) },
    rock: { layer: 'props' },
    deck: {
      layer: 'props',
      lift: 'rise',
      box: (item, floorAt) => ({ x: item.x, y: floorAt(item.x) - 20, width: 40, height: 4 }),
      create: () => ({ props: { rise: 20 } }),
    },
  },
  playAddress: ({ index }, x) => `../../?start=${index}:${x}`,
};

export function testMap() {
  return {
    format: 'arcade-map',
    version: 1,
    kit: 'test',
    name: 'Test',
    layers: [
      { id: 'zones', type: 'regions', items: [{ kind: 'zone', x: 100, width: 320 }] },
      { id: 'ground', type: 'ground', paths: [{ points: [200, 0, 240, 40, 280, 40, 320, 0] }] },
      {
        id: 'props',
        type: 'objects',
        items: [
          { kind: 'rock', x: 50 },
          { kind: 'deck', x: 400 },
        ],
      },
    ],
  };
}
