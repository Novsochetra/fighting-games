// each piece's left edge from the zone's left wall, 60 further on than its design in Pixelize has it
// (scene 10), and its foot over the ground under that edge

const BACK = [
  [2, 'court-hoist-frame', 'behind', -2],
  [106, 'court-stage-high', 'behind', -2],
  [256, 'court-stage-long', 'behind', -18],
  [438, 'court-gate', 'behind', -2],
  [1174, 'court-gate', 'behind', -2],
  [625, 'court-library', 'behind', 69],
  [943, 'court-hanging-stone', 'behind', 6],
  [609, 'court-props', 'behind', -2],
  [759, 'court-props', 'behind', -2],
];

const NEAR = [
  [700, 'court-camp', 'ground', -2],
  [812, 'court-dug-heap', 'ground', -2],
  [1054, 'court-keeper-monkey', 'ground', -6],
  [1140, 'court-keeper-eagle', 'ground', 2],
  [1357, 'court-keeper-lion', 'ground', 2],
  [104, 'court-lintels', 'ground', -2],
  [186, 'court-jar-red', 'ground', 2],
  [1087, 'court-incense', 'ground', -4],
  [1116, 'court-dish', 'ground', -4],
  [1286, 'court-fallen', 'ground', -10],
  [1470, 'court-barricade', 'ground', -2],
];

const GREEN = [
  [550, 'court-straw-high', 'ground', -2],
  [360, 'court-straw-middle', 'ground', -2],
  [620, 'court-straw-low', 'ground', 70],
  [826, 'court-straw-low', 'ground', 62],
  [914, 'court-fern-small', 'ground', -2],
  [1296, 'court-straw-middle', 'ground', -2],
  [1172, 'court-blossoms', 'ground', -2],
];

export const COURTS_DRESS = [...BACK, ...NEAR, ...GREEN];
