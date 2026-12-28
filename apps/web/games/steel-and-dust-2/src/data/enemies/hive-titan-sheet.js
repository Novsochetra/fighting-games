// how many frames each row of the Hive Titan's sheet has, his head's rows first, then his claws'
// (concepts/stages/banteay-chhmar/scripts/bc_hive_titan_sheet.py lays it out)
export const HIVE_TITAN_STRIPS = {
  idle: 3,
  walk: 2,
  attack: 2,
  puff: 1,
  hurt: 1,
  ko: 2,
  hang: 1,
  fist: 2,
  palm: 1,
  lean: 1,
  limp: 2,
  wall: 3,
};

// where the thruster of a claw ends in each of its frames, in sheet pixels from the spot under it, and the way its
// flame goes; none while its lights are out
export const HIVE_TITAN_JETS = {
  hang: [{ x: -11, y: -110, way: 'Up' }],
  fist: [
    { x: 1, y: -110, way: 'Up' },
    { x: 1, y: -90, way: 'Up' },
  ],
  palm: [{ x: 65, y: -40, way: 'Side' }],
  lean: [{ x: 54, y: -76, way: 'Lean' }],
  limp: [null, null],
  wall: [
    { x: 0, y: -3, way: 'Down' },
    { x: 0, y: -3, way: 'Down' },
    { x: 0, y: -3, way: 'Down' },
  ],
};
