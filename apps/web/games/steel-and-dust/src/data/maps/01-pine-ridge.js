export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Pine Ridge',
  properties: {
    theme: 'pineRidge',
    boss: 'khan',
    reinforcements: ['grunt', 'knife', 'scrapper'],
    crates: ['sword', 'ration', 'spear', 'ration', 'axe'],
    entry: 'pineRidgeDoorOut',
    endWall: 'pineRidgeDoor',
  },
  layers: [
    {
      id: 'zones',
      type: 'regions',
      items: [
        {
          kind: 'zone',
          x: 300,
          width: 384,
          note: 'a soft swell to meet the first raiders on',
          props: {
            waves: [
              { kinds: ['grunt', 'grunt', 'grunt'] },
              { kinds: ['grunt', 'scrapper', 'grunt'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 984,
          width: 768,
          note: 'a long climb to a knoll, a drop to its shelf and down again; a deck stands over the lock',
          props: {
            waves: [
              { kinds: ['knife', 'grunt'] },
              { kinds: ['grunt', 'scrapper', 'grunt'] },
              { kinds: ['knife', 'scrapper', 'grunt', 'grunt'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2052,
          width: 1152,
          note: 'a hollow between two rocky shoulders, a deck over its floor, then the long rise to the lookout',
          props: {
            waves: [
              { kinds: ['grunt', 'grunt', 'knife'] },
              { kinds: ['scrapper', 'knife'] },
              { kinds: ['grunt', 'knife', 'grunt'], ambush: 'drop' },
              { kinds: ['knife', 'knife', 'scrapper', 'grunt'] },
            ],
          },
        },
        { kind: 'zone', x: 3504, width: 384, props: { label: 'Ridge Lookout', boss: 'khan' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [450, 0, 514, 8, 546, 8, 610, 0] },
        { points: [1044, 0, 1154, 24, 1264, 24, 1264, 12, 1324, 12, 1374, 0] },
        {
          points: [
            1802, 0, 1842, 10, 1862, 10, 1902, 0, 2112, 0, 2202, 20, 2312, 20, 2312, 0, 2522, 0,
            2522, 16, 2672, 16, 2752, 0, 2852, 0, 2962, 8, 3042, 8, 3152, 0,
          ],
        },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 1504, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'tree', x: 1618 },
        { kind: 'platform', x: 2342, props: { width: 80, rise: 34, material: 'planks' } },
        { kind: 'platform', x: 2612, props: { width: 80, rise: 28, material: 'planks' } },
        { kind: 'nest', x: 2792 },
      ],
    },
  ],
};
