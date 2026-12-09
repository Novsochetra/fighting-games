export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Sandstorm Pass',
  note: 'a sand slope up onto a red-rock ledge that steps back down to the road',
  properties: {
    theme: 'sandstormPass',
    boss: 'djinn',
    reinforcements: ['witch', 'assassin', 'monk'],
    crates: ['axe', 'ration', 'sword', 'ration', 'spear', 'ration'],
    entry: 'sandstormPassDoorOut',
    endWall: 'sandstormPassDoor',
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
              { kinds: ['witch', 'grunt', 'assassin'] },
              { kinds: ['juggernaut', 'knife'] },
              { kinds: ['witch', 'juggernaut', 'monk', 'jackal'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          props: {
            waves: [
              { kinds: ['assassin', 'assassin', 'sling'] },
              { kinds: ['scorpion', 'jackal', 'scorpion'], ambush: 'burrow' },
              { kinds: ['juggernaut', 'monk', 'bomber'] },
              { kinds: ['witch', 'witch', 'juggernaut', 'assassin'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2820,
          width: 768,
          props: {
            waves: [
              { kinds: ['hound', 'monk', 'witch'] },
              { kinds: ['juggernaut', 'sentry', 'vulture'] },
              { kinds: ['assassin', 'witch', 'spitter', 'juggernaut'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 3888,
          width: 1152,
          props: {
            waves: [
              { kinds: ['monk', 'monk', 'witch'] },
              { kinds: ['juggernaut', 'shield', 'sling'] },
              { kinds: ['assassin', 'vulture', 'hound'] },
              { kinds: ['witch', 'juggernaut', 'monk', 'assassin'] },
            ],
          },
        },
        { kind: 'zone', x: 5340, width: 384, props: { label: 'Eye of the Storm', boss: 'djinn' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [360, 0, 432, 24, 558, 24, 630, 0, 770, 0, 810, 10, 980, 10, 1020, 0] },
        {
          points: [
            1098, 0, 1138, 10, 1168, 10, 1208, 0, 1428, 0, 1568, 24, 1568, 0, 1568, 0, 1568, 24,
            1628, 24, 1628, 12, 1688, 12, 1688, 0, 2188, 0, 2236, 12, 2400, 12, 2448, 0,
          ],
        },
        {
          points: [
            2560, 0, 2670, 20, 2670, 0, 2880, 0, 2880, 10, 2930, 10, 2930, 20, 3020, 20, 3020, 0,
            3290, 0, 3346, 14, 3484, 14, 3540, 0,
          ],
        },
        {
          points: [
            3948, 0, 4044, 32, 4172, 32, 4268, 0, 4368, 0, 4368, 12, 4418, 12, 4418, 24, 4478, 24,
            4478, 12, 4528, 12, 4528, 0, 4708, 0, 4756, 12, 4940, 12, 4988, 0,
          ],
        },
        { points: [5070, 0, 5118, 16, 5142, 16, 5190, 0] },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'quicksand', x: 675 },
        { kind: 'platform', x: 1908, props: { width: 80, rise: 30, material: 'scaffold' } },
        { kind: 'quicksand', x: 2148 },
        { kind: 'platform', x: 3056, props: { width: 80, rise: 28, material: 'scaffold' } },
        { kind: 'quicksand', x: 3200 },
        { kind: 'platform', x: 4068, props: { width: 80, rise: 28, material: 'scaffold' } },
        { kind: 'quicksand', x: 4628 },
      ],
    },
  ],
};
