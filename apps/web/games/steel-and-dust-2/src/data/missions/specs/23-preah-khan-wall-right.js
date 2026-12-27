// The right end of the Outer Wall, past the painted breach: the walk to the gate, its tower and the roof that falls. What
// goes on past the end of this zone's sheet `HALL_END` lays again. `[offset, name, where, lift]`: a lift counts from the
// ground under the piece, which lies in the tunnel at offsets under the wall's top. `pk_wall_painted.py right` prints the
// lines of what is painted

export const WALL_RIGHT = {
  // up to here the kit is a bare fill under painted stones
  paintedPast: 1152,
  breakables: [
    [764, 'jar', 0, 0, { look: [30, 31] }],
    [964, 'jar', 0, 0, { look: [42, 43] }],
  ],
  under: [
    [1004, 'painted-tower', 'behind'],
    [1106, 'painted-hall', 'behind', -128],
    [1196, 'painted-end', 'behind', -264],
    [973, 'painted-gate', -120],
  ],
  over: [
    [840, 'painted-tuft'],
    // on the tower's broken shoulder
    [1040, 'w-myna-looks', 'behind', 61],
  ],
};
