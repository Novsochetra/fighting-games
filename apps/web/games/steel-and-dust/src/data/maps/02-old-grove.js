export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Old Grove',
  properties: {
    theme: 'oldGrove',
    boss: 'colossus',
    reinforcements: ['scrapper', 'jackal', 'sling'],
    crates: ['ration', 'spear', 'sword', 'ration', 'axe'],
    entry: 'oldGroveDoorOut',
    endWall: 'oldGroveDoor',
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
          note: 'a root crown: a slope up to its top, a sheer step down onto its shoulder and off it',
          props: {
            waves: [
              { kinds: ['scrapper', 'grunt', 'scrapper'] },
              { kinds: ['jackal', 'grunt'] },
              { kinds: ['scrapper', 'jackal', 'grunt', 'knife'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 768,
          note: 'a hollow between two root shoulders; slingers throw from the deck over it',
          props: {
            waves: [
              { kinds: ['sling', 'grunt', 'grunt'] },
              { kinds: ['jackal', 'jackal', 'scrapper'], ambush: 'drop' },
              { kinds: ['sling', 'scrapper', 'knife', 'jackal'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2436,
          width: 1152,
          note: "the great root: up its flank to the crown and down its broken steps, a fallen trunk to jump, and the slingers' deck past it",
          props: {
            waves: [
              { kinds: ['knife', 'sling', 'scrapper'] },
              { kinds: ['jackal', 'grunt', 'jackal'] },
              { kinds: ['sling', 'sling', 'scrapper'] },
              { kinds: ['scrapper', 'jackal', 'knife', 'sling'] },
            ],
          },
        },
        { kind: 'zone', x: 3888, width: 384, props: { label: 'Root Hollow', boss: 'colossus' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [360, 0, 450, 18, 490, 30, 570, 30, 570, 18, 630, 18, 700, 0] },
        {
          points: [
            1118, 0, 1148, 12, 1188, 12, 1218, 0, 1428, 0, 1428, 20, 1518, 20, 1568, 0, 1658, 0,
            1708, 14, 1748, 14, 1798, 0,
          ],
        },
        {
          points: [
            2496, 0, 2586, 20, 2636, 36, 2706, 36, 2706, 24, 2756, 24, 2756, 12, 2806, 12, 2856, 0,
            2936, 0, 2936, 18, 3056, 18, 3136, 0, 3316, 0, 3376, 10, 3456, 10, 3516, 0,
          ],
        },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 820, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'nest', x: 990 },
        { kind: 'platform', x: 1573, props: { width: 80, rise: 36, material: 'planks' } },
        { kind: 'tree', x: 1975 },
        { kind: 'platform', x: 3156, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'platform', x: 3376, props: { width: 80, rise: 34, material: 'planks' } },
      ],
    },
  ],
};
