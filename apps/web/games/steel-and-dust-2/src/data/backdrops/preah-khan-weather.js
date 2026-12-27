// the air of Preah Khan, ready to be laid in a zone's `ambient`: its dust, its wind and its sun. Offsets are
// from the zone's left wall, rows from the top of the screen. The wind blows left, against the hero

const frames = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// every picture these need: the backdrop's `fx`, with a zone's own names after them
export const PREAH_KHAN_FX = [
  ...frames('gust-bank', 8),
  ...frames('gust-tail', 8),
  ...frames('dust-burst', 12),
  ...frames('dust-burst-stone', 6),
  ...frames('dust-burst-wall', 12),
  ...frames('stone-burst', 9),
  ...frames('dust-ring', 9),
  ...frames('stone-spill', 9),
  'halo-sun',
  'halo-amber',
  'halo-candle',
  'halo-furnace',
  'pool-amber',
  'pool-ember',
];

// the bits of straw and the dust a raider bursts out of his cover in. `straw` alone: the man in a hat the air
// draws over a cover by itself is none of this road's. It is over the cover and behind the raider: in front of him the
// dust hid his leap
export const DUST_TELL = {
  ...{ kind: 'hideTell', plane: 'behind', part: 'straw' },
  ...{ burst: 'dust-burst', burstFrames: 12, burstTicks: 36, burstFoot: 26 },
};

const OPEN_ROWS = { top: 40, bottom: 178 };

// the wind seen all the time, before it ever pushes: a few long wisps of sand behind the fighters, between two rows
export const windStreaks = ({ count = 11, speed = 2.6, ...rows } = {}) => ({
  ...{ kind: 'windWisps', plane: 'back', color: 'stormStreaks' },
  ...{ count, speed, length: 58, bends: 4, drift: 1 },
  ...OPEN_ROWS,
  ...rows,
});

// and grains of sand hopping along the ground whose walk line is `floor`
export const hoppingSand = (floor = 184, { count = 26, speed = 1 } = {}) => ({
  ...{ kind: 'sandDrift', hops: true, plane: 'front', count, drift: 1, wind: -speed, walk: floor },
});

// a gust of the zone's own wind or a boss's gale, told by the sim: a bank of dust rolls in along the ground as its
// warning
export const gustBank = { kind: 'gustBank', plane: 'along' };

// and long wisps fly by between the `rows` while it blows, all of it behind the fighters. `bank`: how the dust is a zone's own
export const gust = (rows, bank) => [
  { ...gustBank, ...bank },
  { kind: 'sandGust', plane: 'along', color: 'stormStreaks', rows },
];

// `dark`: the spans of the zone, in its own offsets, where its walls lie in the dark, and the leaves before them
export const blownLeaves = ({ count = 6, speed = 0.8, color = 'leaves', dark = [] } = {}) => ({
  ...{ kind: 'blownLeaves', plane: 'front', count, drift: 1.1, wind: -speed, color, dark },
});
