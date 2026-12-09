export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Firefly Hollow',
  properties: {
    theme: 'fireflyHollow',
    boss: 'gnoll',
    reinforcements: ['hound', 'monk', 'vulture'],
    crates: ['ration', 'sword', 'spear', 'ration', 'axe', 'ration'],
    entry: 'fireflyHollowDoorOut',
    endWall: 'fireflyHollowDoor',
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
          note: "mossy stones: a slope, a step up to the old wall's top and a long slope down",
          props: {
            waves: [
              { kinds: ['monk', 'grunt', 'monk'] },
              { kinds: ['vulture', 'hound', 'knife'] },
              { kinds: ['monk', 'vulture', 'scorpion', 'hound'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          note: 'the hollow itself: a deck over its floor between two shoulders, then the great mound',
          props: {
            waves: [
              { kinds: ['assassin', 'monk', 'sling'] },
              { kinds: ['vulture', 'vulture', 'shield'] },
              { kinds: ['assassin', 'monk', 'assassin'], ambush: 'drop' },
              { kinds: ['assassin', 'vulture', 'monk', 'hound'] },
            ],
          },
        },
        { kind: 'zone', x: 2820, width: 384, props: { label: 'Khan Returns', boss: 'khan' } },
        {
          kind: 'zone',
          x: 3504,
          width: 768,
          note: 'a crossing: a slope to a drop, a deck over the gap and a ledge on the far side',
          props: {
            waves: [
              { kinds: ['monk', 'sentry', 'assassin'] },
              { kinds: ['hound', 'hound', 'vulture'] },
              { kinds: ['assassin', 'monk', 'sentry', 'shield'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 4572,
          width: 768,
          note: "the bone pens' earthwork: up a slope, a step to its top, broken steps down the back",
          props: {
            waves: [
              { kinds: ['vulture', 'monk', 'assassin', 'spitter'] },
              { kinds: ['hound', 'assassin', 'monk', 'vulture'] },
            ],
          },
        },
        { kind: 'zone', x: 5640, width: 384, props: { label: 'Bone Pens', boss: 'gnoll' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [360, 0, 420, 14, 500, 14, 500, 24, 570, 24, 650, 0] },
        {
          points: [
            1428, 0, 1518, 24, 1588, 24, 1588, 0, 1698, 0, 1698, 16, 1748, 16, 1788, 0, 1868, 0,
            1958, 28, 2018, 28, 2108, 0,
          ],
        },
        {
          points: [
            3574, 0, 3704, 20, 3704, 0, 3804, 0, 3804, 14, 3844, 14, 3884, 0, 3984, 0, 4044, 10,
            4124, 10, 4184, 0,
          ],
        },
        {
          points: [
            4322, 0, 4362, 10, 4382, 10, 4422, 0, 4632, 0, 4722, 16, 4722, 24, 4822, 24, 4822, 12,
            4872, 12, 4922, 0,
          ],
        },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 776, props: { width: 80, rise: 30, material: 'planks-night' } },
        { kind: 'tree', x: 910 },
        { kind: 'platform', x: 1604, props: { width: 80, rise: 36, material: 'planks-night' } },
        { kind: 'platform', x: 2228, props: { width: 80, rise: 32, material: 'planks-night' } },
        { kind: 'nest', x: 2408 },
        { kind: 'platform', x: 3714, props: { width: 80, rise: 36, material: 'planks-night' } },
        { kind: 'platform', x: 5048, props: { width: 80, rise: 28, material: 'planks-night' } },
        { kind: 'tree', x: 5185 },
        { kind: 'nest', x: 4972 },
      ],
    },
  ],
};
