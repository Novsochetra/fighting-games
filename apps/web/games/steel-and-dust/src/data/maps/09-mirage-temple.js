export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Mirage Temple',
  properties: {
    theme: 'mirageTemple',
    boss: 'pharaoh',
    reinforcements: ['ghoul', 'tombguard', 'witch'],
    crates: ['sword', 'ration', 'axe', 'spear', 'ration', 'sword'],
    entry: 'mirageTempleDoorOut',
    endWall: 'mirageTempleDoor',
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
              { kinds: ['ghoul', 'ghoul', 'ghoul'] },
              { kinds: ['tombguard', 'ghoul', 'witch'] },
              { kinds: ['tombguard', 'tombguard', 'ghoul', 'spitter'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          props: {
            waves: [
              { kinds: ['ghoul', 'witch', 'assassin'] },
              { kinds: ['tombguard', 'ghoul', 'sentry'] },
              { kinds: ['ghoul', 'ghoul', 'scorpion'], ambush: 'burrow' },
              { kinds: ['tombguard', 'witch', 'ghoul', 'scorpion'] },
            ],
          },
        },
        { kind: 'zone', x: 2820, width: 384, props: { label: 'Serpent Shrine', boss: 'cobra' } },
        {
          kind: 'zone',
          x: 3504,
          width: 768,
          props: {
            waves: [
              { kinds: ['ghoul', 'tombguard', 'vulture'] },
              { kinds: ['witch', 'witch', 'ghoul'] },
              { kinds: ['tombguard', 'ghoul', 'juggernaut', 'spitter'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 4572,
          width: 1152,
          props: {
            waves: [
              { kinds: ['ghoul', 'ghoul', 'tombguard'] },
              { kinds: ['assassin', 'witch', 'ghoul'] },
              { kinds: ['tombguard', 'tombguard', 'monk'] },
              { kinds: ['ghoul', 'tombguard', 'witch', 'ghoul'] },
            ],
          },
        },
        { kind: 'zone', x: 6024, width: 384, props: { label: 'Sun Throne', boss: 'pharaoh' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [390, 0, 470, 24, 560, 24, 640, 0, 800, 0, 850, 10, 950, 10, 1000, 0] },
        {
          points: [
            1438, 0, 1438, 8, 1456, 8, 1456, 16, 1474, 16, 1474, 24, 1492, 24, 1492, 32, 1562, 32,
            1562, 24, 1580, 24, 1580, 16, 1598, 16, 1598, 8, 1616, 8, 1616, 0, 1848, 0, 2008, 20,
            2008, 0, 2198, 0, 2254, 14, 2392, 14, 2448, 0,
          ],
        },
        { points: [2530, 0, 2570, 12, 2640, 12, 2680, 0] },
        {
          points: [
            3234, 0, 3354, 16, 3354, 0, 3564, 0, 3654, 30, 3744, 30, 3834, 0, 3984, 0, 4032, 12,
            4176, 12, 4224, 0,
          ],
        },
        {
          points: [
            4632, 0, 4632, 8, 4648, 8, 4648, 16, 4664, 16, 4664, 24, 4680, 24, 4680, 32, 4696, 32,
            4696, 40, 4786, 40, 4786, 32, 4802, 32, 4802, 24, 4818, 24, 4818, 16, 4834, 16, 4834, 8,
            4850, 8, 4850, 0, 5052, 0, 5112, 20, 5252, 20, 5312, 0, 5392, 0, 5440, 12, 5584, 12,
            5632, 0,
          ],
        },
        { points: [5734, 0, 5734, 8, 5748, 8, 5748, 16, 5808, 16, 5808, 8, 5822, 8, 5822, 0] },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 470, props: { width: 80, rise: 30, material: 'slab' } },
        { kind: 'boulder', x: 640 },
        { kind: 'platform', x: 1508, props: { width: 80, rise: 28, material: 'slab' } },
        { kind: 'platform', x: 2028, props: { width: 80, rise: 30, material: 'slab' } },
        { kind: 'spike-trap', x: 1734 },
        { kind: 'platform', x: 3664, props: { width: 80, rise: 30, material: 'slab' } },
        { kind: 'spike-trap', x: 3910 },
        { kind: 'boulder', x: 3700 },
        { kind: 'platform', x: 5132, props: { width: 80, rise: 28, material: 'slab' } },
        { kind: 'spike-trap', x: 4952 },
        { kind: 'boulder', x: 5300 },
      ],
    },
  ],
};
