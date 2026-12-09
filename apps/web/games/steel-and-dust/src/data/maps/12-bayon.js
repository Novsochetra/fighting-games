export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Bayon',
  properties: {
    theme: 'bayon',
    boss: 'guardian',
    reinforcements: ['ghoul', 'assassin', 'witch'],
    crates: ['sword', 'ration', 'axe', 'ration', 'spear', 'ration', 'sword', 'axe'],
    entry: 'bayonDoorOut',
    endWall: 'bayonDoor',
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
            label: 'South Gate',
            waves: [
              { kinds: ['ghoul', 'sentry', 'ghoul', 'tombguard'] },
              { kinds: ['assassin', 'witch', 'monk', 'vulture'] },
              { kinds: ['juggernaut', 'sentry', 'shield', 'witch'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          props: {
            label: 'Terrace of the Elephants',
            waves: [
              { kinds: ['vulture', 'sentry', 'tombguard', 'monk'] },
              { kinds: ['assassin', 'ghoul', 'assassin', 'ghoul'], ambush: 'drop' },
              { kinds: ['juggernaut', 'sentry', 'monk'] },
              { kinds: ['shield', 'witch', 'tombguard', 'assassin'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2820,
          width: 384,
          props: { label: 'Terrace of the Leper King', boss: 'pharaoh' },
        },
        {
          kind: 'zone',
          x: 3504,
          width: 1152,
          props: {
            label: 'Gallery of the Cham Wars',
            waves: [
              { kinds: ['monk', 'sentry', 'monk', 'vulture'] },
              { kinds: ['tombguard', 'witch', 'juggernaut'] },
              { kinds: ['assassin', 'sentry', 'ghoul', 'witch'] },
              { kinds: ['juggernaut', 'witch', 'tombguard', 'sentry'] },
            ],
          },
        },
        { kind: 'zone', x: 4956, width: 384, props: { label: 'Inner Gallery', boss: 'brute' } },
        {
          kind: 'zone',
          x: 5640,
          width: 1152,
          props: {
            label: 'Forest of Faces',
            waves: [
              { kinds: ['ghoul', 'sentry', 'assassin', 'witch'] },
              { kinds: ['juggernaut', 'vulture', 'tombguard', 'monk'] },
              { kinds: ['shield', 'witch', 'ghoul', 'sentry'] },
              { kinds: ['juggernaut', 'sentry', 'juggernaut', 'witch'] },
            ],
          },
        },
        { kind: 'zone', x: 7092, width: 384, props: { label: 'Face of Bayon', boss: 'guardian' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [356, 0, 386, 10, 420, 10, 450, 0, 490, 0, 550, 18, 550, 0] },
        {
          points: [
            1128, 0, 1128, 12, 1158, 12, 1158, 20, 1198, 20, 1198, 8, 1228, 8, 1228, 0, 1428, 0,
            1428, 8, 1440, 8, 1440, 16, 1452, 16, 1452, 24, 1712, 24, 1712, 16, 1724, 16, 1724, 8,
            1736, 8, 1736, 0, 1838, 0, 1868, 10, 1898, 10, 1928, 0, 1928, 0, 1968, 16, 2018, 16,
            2058, 0,
          ],
        },
        { points: [2560, 0, 2560, 12, 2574, 12, 2574, 24, 2588, 24, 2588, 12, 2648, 12, 2648, 0] },
        {
          points: [
            3254, 0, 3284, 10, 3324, 10, 3354, 0, 3564, 0, 3564, 8, 3574, 8, 3574, 16, 3834, 16,
            3834, 0, 3974, 0, 3998, 12, 4080, 12, 4104, 0, 4144, 0, 4224, 20, 4224, 0,
          ],
        },
        {
          points: [
            4706, 0, 4706, 8, 4722, 8, 4722, 16, 4738, 16, 4738, 24, 4788, 24, 4788, 16, 4804, 16,
            4804, 8, 4820, 8, 4820, 0,
          ],
        },
        {
          points: [
            5700, 0, 5700, 20, 5780, 20, 5780, 0, 5900, 0, 5900, 24, 5990, 24, 5990, 0, 6100, 0,
            6128, 14, 6172, 14, 6200, 0, 6240, 0, 6240, 12, 6256, 12, 6256, 24, 6316, 24, 6316, 12,
            6332, 12, 6332, 0,
          ],
        },
        { points: [6842, 0, 6866, 12, 6898, 12, 6922, 0] },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 570, props: { width: 80, rise: 30, material: 'lintel' } },
        { kind: 'platform', x: 788, props: { width: 80, rise: 34, material: 'lintel' } },
        { kind: 'platform', x: 946, props: { width: 80, rise: 26, material: 'lintel' } },
        { kind: 'platform', x: 1548, props: { width: 80, rise: 26, material: 'lintel' } },
        { kind: 'platform', x: 1888, props: { width: 80, rise: 36, material: 'lintel' } },
        { kind: 'platform', x: 2198, props: { width: 80, rise: 30, material: 'lintel' } },
        { kind: 'platform', x: 2368, props: { width: 80, rise: 24, material: 'lintel' } },
        { kind: 'tower', x: 2323 },
        { kind: 'platform', x: 3624, props: { width: 80, rise: 26, material: 'lintel' } },
        { kind: 'platform', x: 3734, props: { width: 80, rise: 30, material: 'lintel' } },
        { kind: 'platform', x: 4354, props: { width: 80, rise: 28, material: 'lintel' } },
        { kind: 'platform', x: 4534, props: { width: 80, rise: 32, material: 'lintel' } },
        { kind: 'slab', x: 3904 },
        { kind: 'slab', x: 4294 },
        { kind: 'slab', x: 4484 },
        { kind: 'platform', x: 5800, props: { width: 80, rise: 32, material: 'lintel' } },
        { kind: 'platform', x: 6160, props: { width: 80, rise: 30, material: 'lintel' } },
        { kind: 'platform', x: 6460, props: { width: 80, rise: 34, material: 'lintel' } },
        { kind: 'platform', x: 6630, props: { width: 80, rise: 26, material: 'lintel' } },
        { kind: 'tower', x: 6030 },
        { kind: 'tower', x: 6585 },
      ],
    },
  ],
};
