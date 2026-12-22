// what each picture in dress/ stands on says how deep it is laid: a contact shadow or the rings on
// the water are its two lowest rows
export const ON_SHADOW = [
  'straw-heap',
  'fish-trap',
  'water-jar',
  'mortar',
  'lotus-pot',
  'krama-stump',
  'cask',
];

// set into a wall or built into the dike
export const NO_SHADOW = ['snails', 'roots-2'];

const LOOP3 = [0, 1, 2];
const LOOP4 = [0, 1, 2, 3];
const LOOP6 = [0, 1, 2, 3, 4, 5];
const LOOP8 = [0, 1, 2, 3, 4, 5, 6, 7];

// name: [frames in their order, a number repeated is a rest, ticks a frame, rows into the ground]
export const MOVING = {
  'rice-a': [[0, 1, 2, 1], 17, 2],
  'rice-b': [[0, 1, 2, 1], 19, 2],
  grass: [[0, 1, 2, 1], 15, 2],
  'lotus-tall': [[0, 0, 1], 34, 0],
  drain: [LOOP4, 5, 0],
  'puddle-24': [LOOP3, 14, 2],
  'puddle-36': [LOOP3, 16, 2],
  washing: [LOOP6, 9, 2],
  stove: [LOOP4, 7, 2],
  bananas: [LOOP8, 12, 0],
  gourd: [LOOP8, 10, 0],
  'hung-pot': [LOOP8, 12, 0],
  garland: [LOOP8, 9, 0],
  'hung-paddle': [LOOP8, 13, 0],
  'jar-hung': [LOOP8, 16, 0],
  lantern: [LOOP8, 9, 0],
  'gong-swing': [LOOP4, 8, 2],
  'spirit-house': [LOOP6, 9, 2],
  'float-log': [LOOP4, 22, 2],
  'float-coconuts': [LOOP4, 15, 2],
  'float-basket': [LOOP4, 17, 2],
  'float-boat': [LOOP4, 23, 2],
  'float-weeds': [LOOP4, 19, 2],
  heron: [[0, 0, 0, 0, 0, 1], 40, 2],
  'heron-flight': [[2, 3, 4, 3, 4], 5, 2],
  duck: [LOOP4, 14, 2],
  ducklings: [LOOP4, 12, 2],
  cat: [[0, 0, 0, 1, 0, 1], 18, 2],
};
