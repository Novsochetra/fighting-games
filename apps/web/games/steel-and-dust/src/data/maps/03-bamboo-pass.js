export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Bamboo Pass',
  properties: {
    theme: 'bambooPass',
    boss: 'ironhorn',
    reinforcements: ['hound', 'grunt', 'bomber'],
    crates: ['axe', 'ration', 'sword', 'spear', 'ration'],
    entry: 'bambooPassDoorOut',
    endWall: 'bambooPassDoor',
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
          note: 'shrine steps low enough to walk, up to a terrace and down the far side; bombers get a deck',
          props: {
            waves: [
              { kinds: ['hound', 'grunt', 'hound'] },
              { kinds: ['bomber', 'grunt', 'knife'] },
              { kinds: ['hound', 'bomber', 'scrapper', 'grunt'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 768,
          note: 'the pass: a slope and a step up to a cut, a drop into the gully, a soft rise in the lock',
          props: {
            waves: [
              { kinds: ['jackal', 'hound', 'sling'] },
              { kinds: ['bomber', 'bomber', 'grunt'] },
              { kinds: ['hound', 'hound', 'knife', 'sling'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2436,
          width: 1152,
          note: 'the great stair to the upper terrace and its long slope down, then a ledge to jump',
          props: {
            waves: [
              { kinds: ['bomber', 'scrapper', 'jackal'] },
              { kinds: ['jackal', 'knife', 'grunt'], ambush: 'drop' },
              { kinds: ['sling', 'bomber', 'grunt'] },
              { kinds: ['hound', 'jackal', 'bomber', 'scrapper'] },
            ],
          },
        },
        { kind: 'zone', x: 3888, width: 384, props: { label: 'Shrine Gate', boss: 'ironhorn' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        {
          points: [
            360, 0, 360, 8, 410, 8, 410, 16, 460, 16, 460, 24, 540, 24, 540, 16, 580, 16, 580, 8,
            620, 8, 620, 0,
          ],
        },
        {
          points: [
            1118, 0, 1118, 8, 1188, 8, 1188, 0, 1438, 0, 1528, 14, 1528, 22, 1638, 22, 1638, 0,
            1908, 0, 1968, 12, 2036, 12, 2096, 0,
          ],
        },
        {
          points: [
            2496, 0, 2496, 8, 2532, 8, 2532, 16, 2568, 16, 2568, 24, 2604, 24, 2604, 32, 2684, 32,
            2744, 12, 2794, 12, 2844, 0, 2996, 0, 2996, 14, 3096, 14, 3156, 0,
          ],
        },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 640, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'tree', x: 900 },
        { kind: 'platform', x: 1653, props: { width: 80, rise: 34, material: 'planks' } },
        { kind: 'nest', x: 1818 },
        { kind: 'platform', x: 2906, props: { width: 80, rise: 36, material: 'planks' } },
        { kind: 'platform', x: 3336, props: { width: 80, rise: 32, material: 'planks' } },
        { kind: 'tree', x: 3455 },
        { kind: 'nest', x: 3216 },
      ],
    },
  ],
};
