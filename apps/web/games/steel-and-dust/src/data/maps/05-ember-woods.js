export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Ember Woods',
  properties: {
    theme: 'emberWoods',
    boss: 'queen',
    reinforcements: ['scorpion', 'sentry', 'jackal'],
    crates: ['spear', 'ration', 'axe', 'sword', 'ration'],
    entry: 'emberWoodsDoorOut',
    endWall: 'emberWoodsDoor',
  },
  layers: [
    {
      id: 'zones',
      type: 'regions',
      items: [
        {
          kind: 'zone',
          x: 300,
          width: 768,
          note: 'a leaf-deep hill, climbed on a long slope and left by a step down to its shoulder',
          props: {
            waves: [
              { kinds: ['scorpion', 'scorpion', 'jackal'] },
              { kinds: ['sentry', 'grunt', 'scorpion'] },
              { kinds: ['scorpion', 'sentry', 'hound', 'knife'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          note: 'the ember ridge: up to its crest and down a broken step; then two rises of rock and a deck over the lock for the sentries',
          props: {
            waves: [
              { kinds: ['sentry', 'shield', 'scorpion'] },
              { kinds: ['scorpion', 'scorpion', 'bomber'] },
              { kinds: ['jackal', 'knife', 'jackal'], ambush: 'drop' },
              { kinds: ['scorpion', 'shield', 'sentry', 'hound'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2820,
          width: 768,
          note: 'a leaf hollow between two low knolls, a deck over it',
          props: {
            waves: [
              { kinds: ['scorpion', 'knife', 'sentry'] },
              { kinds: ['bomber', 'scorpion', 'spitter'] },
              { kinds: ['sentry', 'sentry', 'scorpion', 'shield'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 3888,
          width: 768,
          note: 'a fallen trunk to jump, then a long bank of leaves to fight down from',
          props: {
            waves: [
              { kinds: ['scorpion', 'scorpion', 'scorpion', 'jackal'] },
              { kinds: ['sentry', 'shield', 'scorpion', 'bomber'] },
            ],
          },
        },
        { kind: 'zone', x: 4956, width: 384, props: { label: 'Hive Heart', boss: 'queen' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        {
          points: [
            360, 0, 480, 24, 560, 24, 560, 12, 610, 12, 650, 0, 860, 0, 910, 8, 970, 8, 1020, 0,
          ],
        },
        {
          points: [
            1118, 0, 1158, 10, 1188, 10, 1228, 0, 1438, 0, 1528, 20, 1578, 34, 1668, 34, 1668, 18,
            1728, 18, 1778, 0, 1848, 0, 1848, 10, 1908, 10, 1908, 20, 1978, 20, 2058, 0,
          ],
        },
        { points: [2880, 0, 2930, 18, 2970, 18, 3020, 0, 3090, 0, 3130, 12, 3180, 12, 3220, 0] },
        {
          points: [
            3638, 0, 3638, 12, 3688, 12, 3738, 0, 3968, 0, 3968, 16, 4038, 16, 4038, 0, 4088, 0,
            4148, 14, 4228, 14, 4288, 0, 4408, 0, 4478, 6, 4546, 6, 4616, 0,
          ],
        },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 776, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'platform', x: 1583, props: { width: 80, rise: 28, material: 'planks' } },
        { kind: 'platform', x: 2068, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'platform', x: 2268, props: { width: 80, rise: 28, material: 'planks' } },
        { kind: 'tree', x: 2210 },
        { kind: 'nest', x: 2428 },
        { kind: 'platform', x: 3010, props: { width: 80, rise: 36, material: 'planks' } },
        { kind: 'tree', x: 3400 },
        { kind: 'nest', x: 3260 },
        { kind: 'platform', x: 4118, props: { width: 80, rise: 30, material: 'planks' } },
      ],
    },
  ],
};
