export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: "Warden's Fortress",
  note: 'fortress stairs: a flight of walkable steps up to a landing and a flight back down the cliff road climbs from the temple ruins through the Outer Gate and the Inner Keep, and up a last flight of stairs to the Warden Hall, which stands 16px above the road',
  properties: {
    theme: 'wardenFortress',
    boss: 'brute',
    reinforcements: ['grunt', 'knife', 'sling'],
    crates: ['axe', 'ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
    entry: 'wardenFortressDoorOut',
    endWall: 'wardenFortressDoor',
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
              { kinds: ['shield', 'grunt', 'knife'] },
              { kinds: ['sentry', 'stoker', 'jackal'] },
              { kinds: ['shield', 'juggernaut', 'sling', 'knife'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          props: {
            waves: [
              { kinds: ['assassin', 'hound', 'bomber'] },
              { kinds: ['tombguard', 'ghoul', 'spitter'] },
              { kinds: ['monk', 'assassin', 'monk'], ambush: 'drop' },
              { kinds: ['juggernaut', 'shield', 'sentry', 'assassin'] },
            ],
          },
        },
        { kind: 'zone', x: 2820, width: 384, props: { label: 'Outer Gate', boss: 'ironhorn' } },
        {
          kind: 'zone',
          x: 3504,
          width: 1152,
          props: {
            waves: [
              { kinds: ['scorpion', 'scorpion', 'stoker'] },
              { kinds: ['witch', 'tombguard', 'hound'] },
              { kinds: ['bomber', 'sentry', 'monk'] },
              { kinds: ['juggernaut', 'stoker', 'shield', 'spitter'] },
            ],
          },
        },
        { kind: 'zone', x: 4956, width: 384, props: { label: 'Inner Keep', boss: 'queen' } },
        {
          kind: 'zone',
          x: 5640,
          width: 768,
          props: {
            waves: [
              { kinds: ['assassin', 'monk', 'vulture', 'knife'] },
              { kinds: ['juggernaut', 'shield', 'witch', 'sentry'] },
            ],
          },
        },
        { kind: 'zone', x: 6708, width: 384, props: { label: 'Warden Hall', boss: 'brute' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        {
          points: [
            380, 0, 500, 24, 550, 24, 550, 16, 580, 16, 580, 8, 610, 8, 610, 0, 800, 0, 848, 12,
            952, 12, 1000, 0,
          ],
        },
        {
          points: [
            1098, 0, 1128, 10, 1168, 10, 1198, 0, 1438, 0, 1438, 8, 1468, 8, 1468, 16, 1498, 16,
            1498, 24, 1528, 24, 1528, 32, 1558, 32, 1658, 32, 1658, 24, 1688, 24, 1688, 16, 1718,
            16, 1718, 8, 1748, 8, 1748, 0, 1928, 0, 1988, 24, 2048, 24, 2108, 0, 2188, 0, 2244, 14,
            2372, 14, 2428, 0,
          ],
        },
        { points: [2560, 0, 2590, 10, 2630, 10, 2660, 0] },
        {
          points: [
            3214, 0, 3250, 12, 3278, 12, 3314, 0, 3564, 0, 3734, 24, 3734, 0, 3974, 0, 3974, 8,
            4000, 8, 4000, 16, 4026, 16, 4026, 24, 4052, 24, 4112, 24, 4112, 16, 4138, 16, 4138, 8,
            4164, 8, 4164, 0, 4334, 0, 4394, 12, 4514, 12, 4574, 0,
          ],
        },
        {
          points: [
            5360, 0, 5400, 14, 5430, 14, 5470, 0, 5700, 0, 5790, 36, 5880, 36, 5970, 0, 6120, 0,
            6168, 12, 6282, 12, 6330, 0, 6410, 0, 6410, 8, 6440, 8, 6440, 16, 6708, 16,
          ],
        },
        { points: [6708, 16, 7092, 16] },
      ],
    },
    { id: 'water', type: 'regions', items: [] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 490, props: { width: 80, rise: 26, material: 'rampart' } },
        { kind: 'platform', x: 1558, props: { width: 80, rise: 26, material: 'rampart' } },
        { kind: 'platform', x: 1978, props: { width: 80, rise: 28, material: 'rampart' } },
        { kind: 'platform', x: 3764, props: { width: 80, rise: 28, material: 'rampart' } },
        { kind: 'platform', x: 5790, props: { width: 80, rise: 26, material: 'rampart' } },
      ],
    },
  ],
};
