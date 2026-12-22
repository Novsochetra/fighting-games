const numbered = (name, count) => Array.from({ length: count }, (_, i) => `${name}-${i}`);

// on two rows of shade, which sink into the ground
export const STANDING = [
  'cut-chips-1',
  ...numbered('cut-boulder', 2),
  'cut-jar-0',
  'cut-leaves-0',
  'cut-roller',
  'terrace-petals',
  'terrace-sprig',
  'terrace-rope',
  'raid-bedrolls-1',
  'raid-sack-0',
];

// set into a wall or grown on it, with no shade: laid down a face by a negative raise
export const IN_WALL = [
  'cut-crack-1',
  ...numbered('cut-moss', 3),
  'cut-socket',
  'cave-crack-1',
  'cave-moss-1',
];

// plants on the ground, which the storm's wind bends to the right and lets go
export const BENDING = [
  ...numbered('cut-fern', 2),
  'cut-flower-0',
  ...numbered('terrace-fern', 2),
  ...numbered('terrace-grass', 2),
];

export const TRAILING = numbered('terrace-creeper', 3);

export const PUDDLES = ['cut', 'cave', 'terrace'].flatMap((zone) => numbered(`${zone}-puddle`, 2));
