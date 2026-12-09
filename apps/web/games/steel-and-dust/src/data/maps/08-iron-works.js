export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Iron Works',
  note: 'the foundry past the barricade: slag heaps to fight over, iron stairs up to the gantries and catwalks for the crossbows, and level ground before the Slag Gate and the Great Furnace',
  properties: {
    theme: 'ironWorks',
    boss: 'furnace',
    reinforcements: ['stoker', 'scrapper', 'sentry'],
    crates: ['spear', 'ration', 'axe', 'sword', 'ration', 'axe'],
    entry: 'ironWorksDoorOut',
    endWall: 'ironWorksDoor',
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
          props: {
            waves: [
              { kinds: ['stoker', 'scrapper', 'stoker'] },
              { kinds: ['stoker', 'knife', 'stoker'], ambush: 'drop' },
              { kinds: ['stoker', 'stoker', 'sentry', 'scrapper'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          props: {
            waves: [
              { kinds: ['bomber', 'stoker', 'jackal'] },
              { kinds: ['juggernaut', 'shield', 'sentry'] },
              { kinds: ['stoker', 'spitter', 'scrapper'] },
              { kinds: ['juggernaut', 'stoker', 'bomber', 'shield'] },
            ],
          },
        },
        { kind: 'zone', x: 2820, width: 384, props: { label: 'Slag Gate', boss: 'colossus' } },
        {
          kind: 'zone',
          x: 3504,
          width: 768,
          props: {
            waves: [
              { kinds: ['stoker', 'assassin', 'sentry'] },
              { kinds: ['juggernaut', 'juggernaut', 'sling'] },
              { kinds: ['stoker', 'shield', 'witch', 'scrapper'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 4572,
          width: 1152,
          props: {
            waves: [
              { kinds: ['bomber', 'bomber', 'stoker'] },
              { kinds: ['sentry', 'stoker', 'hound'] },
              { kinds: ['juggernaut', 'monk', 'shield'] },
              { kinds: ['stoker', 'juggernaut', 'sentry', 'stoker'] },
            ],
          },
        },
        { kind: 'zone', x: 6024, width: 384, props: { label: 'Great Furnace', boss: 'furnace' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [360, 0, 432, 24, 548, 24, 620, 0, 770, 0, 818, 12, 952, 12, 1000, 0] },
        {
          points: [
            1118, 0, 1154, 12, 1192, 12, 1228, 0, 1438, 0, 1438, 8, 1498, 8, 1498, 16, 1558, 16,
            1558, 24, 1628, 24, 1628, 12, 1688, 12, 1688, 0, 1868, 0, 2048, 20, 2048, 0, 2358, 0,
            2398, 12, 2438, 12, 2478, 0,
          ],
        },
        { points: [2560, 0, 2590, 10, 2650, 10, 2680, 0] },
        {
          points: [
            3244, 0, 3354, 18, 3354, 0, 3574, 0, 3654, 32, 3764, 32, 3844, 0, 4004, 0, 4044, 10,
            4184, 10, 4224, 0,
          ],
        },
        {
          points: [
            4312, 0, 4348, 12, 4386, 12, 4422, 0, 4632, 0, 4632, 8, 4682, 8, 4682, 16, 4732, 16,
            4732, 24, 4782, 24, 4782, 32, 4872, 32, 4872, 20, 4922, 20, 4922, 8, 4972, 8, 4972, 0,
            5092, 0, 5272, 24, 5272, 0, 5412, 0, 5460, 12, 5604, 12, 5652, 0,
          ],
        },
        { points: [5764, 0, 5874, 16, 5874, 0] },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 420, props: { width: 80, rise: 32, material: 'catwalk' } },
        { kind: 'hammer', x: 670 },
        { kind: 'platform', x: 1598, props: { width: 80, rise: 26, material: 'catwalk' } },
        { kind: 'platform', x: 1968, props: { width: 80, rise: 30, material: 'catwalk' } },
        { kind: 'conveyor', x: 2198, props: { segments: 2, direction: -1 } },
        { kind: 'hammer', x: 1768 },
        { kind: 'platform', x: 3634, props: { width: 80, rise: 28, material: 'catwalk' } },
        { kind: 'platform', x: 3864, props: { width: 80, rise: 36, material: 'catwalk' } },
        { kind: 'platform', x: 4800, props: { width: 80, rise: 26, material: 'catwalk' } },
        { kind: 'platform', x: 5152, props: { width: 80, rise: 32, material: 'catwalk' } },
        { kind: 'vent', x: 5032 },
        { kind: 'vent', x: 5352 },
      ],
    },
  ],
};
