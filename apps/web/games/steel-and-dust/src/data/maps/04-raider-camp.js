export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Raider Camp',
  properties: {
    theme: 'raiderCamp',
    boss: 'cobra',
    reinforcements: ['spitter', 'knife', 'shield'],
    crates: ['sword', 'ration', 'spear', 'axe', 'ration'],
    entry: 'raiderCampDoorOut',
    endWall: 'raiderCampDoor',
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
          note: "the camp's earth rampart, jumped at its front and walked off behind; spitters man the lookout past it the camp's black powder, stacked where the raiders work",
          props: {
            waves: [
              { kinds: ['knife', 'spitter', 'grunt'] },
              { kinds: ['shield', 'grunt', 'knife'] },
              { kinds: ['spitter', 'shield', 'jackal', 'knife'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 768,
          note: 'a ditch between two earthworks, with a deck across it for the spitters; the lookout tower stays in sight all through it, and its raiders leap off it at the hero',
          props: {
            waves: [
              { kinds: ['spitter', 'spitter', 'hound'] },
              { kinds: ['knife', 'scrapper', 'jackal'], ambush: 'drop' },
              { kinds: ['knife', 'shield', 'spitter', 'bomber'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2436,
          width: 1152,
          note: 'the stockpile mound with a step down its back, a deck, a rampart and a low rise to the lock',
          props: {
            waves: [
              { kinds: ['hound', 'knife', 'spitter'] },
              { kinds: ['shield', 'shield', 'sling'] },
              { kinds: ['spitter', 'jackal', 'bomber'] },
              { kinds: ['shield', 'spitter', 'knife', 'hound'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 3888,
          width: 768,
          note: 'earth steps up to the gate road and a slope back down',
          props: {
            waves: [
              { kinds: ['spitter', 'sling', 'scrapper', 'knife'] },
              { kinds: ['shield', 'hound', 'spitter', 'jackal'] },
            ],
          },
        },
        { kind: 'zone', x: 4956, width: 384, props: { label: "Serpent's Tent", boss: 'cobra' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        { points: [380, 0, 380, 16, 510, 16, 570, 0] },
        { points: [1428, 0, 1488, 18, 1548, 18, 1548, 0, 1638, 0, 1638, 14, 1698, 14, 1748, 0] },
        {
          points: [
            2196, 0, 2226, 8, 2256, 8, 2286, 0, 2506, 0, 2586, 24, 2706, 24, 2706, 12, 2766, 12,
            2806, 0, 3046, 0, 3046, 16, 3126, 16, 3176, 0, 3276, 0, 3326, 10, 3396, 10, 3446, 0,
          ],
        },
        { points: [3948, 0, 3948, 12, 4018, 12, 4018, 22, 4098, 22, 4158, 10, 4198, 0] },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 600, props: { width: 80, rise: 40, material: 'planks' } },
        { kind: 'platform', x: 860, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'keg', x: 720 },
        { kind: 'keg', x: 950 },
        { kind: 'campfire', x: 820 },
        { kind: 'platform', x: 1554, props: { width: 80, rise: 36, material: 'planks' } },
        { kind: 'keg', x: 1838 },
        { kind: 'keg', x: 2008 },
        { kind: 'campfire', x: 1923 },
        { kind: 'platform', x: 2936, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'platform', x: 2596, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'platform', x: 3466, props: { width: 80, rise: 34, material: 'planks' } },
        { kind: 'keg', x: 2886 },
        { kind: 'keg', x: 3516 },
        { kind: 'campfire', x: 2826 },
        { kind: 'platform', x: 4218, props: { width: 80, rise: 30, material: 'planks' } },
        { kind: 'keg', x: 4318 },
        { kind: 'campfire', x: 4448 },
      ],
    },
  ],
};
