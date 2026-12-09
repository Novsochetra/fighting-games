export const MAP = {
  format: 'arcade-map',
  version: 1,
  kit: 'steel-and-dust',
  name: 'Angkor Wat',
  properties: {
    theme: 'angkorWat',
    boss: 'naga',
    reinforcements: ['spitter', 'monk', 'tombguard'],
    crates: ['spear', 'ration', 'sword', 'ration', 'axe', 'ration', 'sword'],
    entry: 'angkorWatDoorOut',
    endWall: 'angkorWatDoor',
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
          note: 'a breach in the causeway down to the moat: a raider knocked into the water is out at once. It stays clear of the screen the last wave locks, so no raider walks in over it',
          props: {
            label: 'Naga Causeway',
            waves: [
              { kinds: ['monk', 'witch', 'tombguard'] },
              { kinds: ['assassin', 'sentry', 'monk', 'vulture'] },
              { kinds: ['juggernaut', 'sentry', 'tombguard', 'witch'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 1368,
          width: 1152,
          note: 'the strangler fig behind the balustrade is in sight as the gallery opens',
          props: {
            label: 'Gallery of Bas-Reliefs',
            waves: [
              { kinds: ['assassin', 'monk', 'assassin'], ambush: 'drop' },
              { kinds: ['assassin', 'sentry', 'shield', 'spitter'] },
              { kinds: ['monk', 'spitter', 'juggernaut', 'vulture'] },
              { kinds: ['tombguard', 'sentry', 'assassin', 'witch'] },
            ],
          },
        },
        {
          kind: 'zone',
          x: 2820,
          width: 384,
          props: { label: 'Cruciform Cloister', boss: 'djinn' },
        },
        {
          kind: 'zone',
          x: 3504,
          width: 768,
          note: 'the courtyard behind the stairs runs on past the end of the road, so the sanctuary stands up on it',
          props: {
            label: 'Bakan Stairs',
            waves: [
              { kinds: ['monk', 'spitter', 'vulture', 'sentry'] },
              { kinds: ['juggernaut', 'witch', 'assassin', 'monk'] },
              { kinds: ['tombguard', 'sentry', 'juggernaut', 'spitter'] },
            ],
          },
        },
        { kind: 'zone', x: 4572, width: 384, props: { label: 'Bakan Sanctuary', boss: 'naga' } },
      ],
    },
    {
      id: 'ground',
      type: 'ground',
      paths: [
        {
          points: [
            350, 0, 398, 16, 398, 0, 398, 0, 398, 16, 510, 16, 510, 0, 570, 0, 570, 8, 582, 8, 582,
            16, 1192, 16, 1192, 8, 1206, 8, 1206, 0,
          ],
        },
        {
          points: [
            1424, 0, 1424, 8, 1436, 8, 1436, 16, 1448, 16, 1448, 24, 1588, 24, 1588, 36, 1684, 36,
            1684, 20, 1724, 20, 1724, 0, 1928, 0, 1928, 8, 1942, 8, 1942, 16, 1956, 16, 1956, 24,
            1970, 24, 1970, 32, 2050, 32, 2050, 24, 2064, 24, 2064, 16, 2078, 16, 2078, 8, 2092, 8,
            2092, 0,
          ],
        },
        { points: [2570, 0, 2570, 8, 2582, 8, 2582, 16, 2652, 16, 2652, 8, 2664, 8, 2664, 0] },
        {
          points: [
            3264, 0, 3264, 12, 3284, 12, 3284, 24, 3344, 24, 3344, 12, 3364, 12, 3364, 0, 3554, 0,
            3554, 12, 3576, 12, 3576, 24, 3598, 24, 3598, 36, 3754, 36, 3754, 24, 3794, 24, 3794,
            16, 4994, 16, 4994, 0,
          ],
        },
      ],
    },
    { id: 'water', type: 'regions', items: [{ kind: 'moat', x: 610, width: 44 }] },
    {
      id: 'props',
      type: 'objects',
      items: [
        { kind: 'platform', x: 418, props: { width: 80, rise: 28, material: 'lintel' } },
        { kind: 'platform', x: 776, props: { width: 80, rise: 24, material: 'lintel' } },
        { kind: 'platform', x: 940, props: { width: 80, rise: 32, material: 'lintel' } },
        { kind: 'platform', x: 1496, props: { width: 80, rise: 28, material: 'lintel' } },
        { kind: 'platform', x: 1838, props: { width: 80, rise: 30, material: 'lintel' } },
        { kind: 'platform', x: 2168, props: { width: 80, rise: 30, material: 'lintel' } },
        { kind: 'platform', x: 2378, props: { width: 80, rise: 26, material: 'lintel' } },
        { kind: 'platform', x: 3634, props: { width: 80, rise: 24, material: 'lintel' } },
        { kind: 'platform', x: 3974, props: { width: 80, rise: 26, material: 'lintel' } },
        { kind: 'platform', x: 4150, props: { width: 80, rise: 30, material: 'lintel' } },
      ],
    },
  ],
};
