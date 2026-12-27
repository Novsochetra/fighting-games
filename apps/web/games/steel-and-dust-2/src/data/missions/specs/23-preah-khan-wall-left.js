// The left end of the Outer Wall, before the painted scaffold: the landing over its sluice, the old gate, the stair and the yard with the
// raiders' load. `[offset, name, where, lift]`: a lift counts from the ground under the piece. `pk_wall_painted.py left`
// prints the lines of the painted pictures

export const WALL_LEFT = {
  // from here on the kit is a bare fill under painted stones
  paintedFrom: -150,
  breakables: [
    [164, 'jar', 'top', 0, { look: [38, 39] }],
    [150, 'basket', 0, 0, { look: [40, 41] }],
  ],
  under: [
    [79, 'painted-long', 'behind', -10],
    [91, 'painted-closed', -10],
    [107, 'painted-crown', 74],
    [69, 'painted-west', -72],
    [93, 'painted-lamps', 32],
  ],
  over: [
    [280, 'painted-behind'],
    [-80, 'w-sparrows'],
    [18, 'w-myna', 'behind', 40],
    [190, 'w-myna-picks', 'behind', 66],
  ],
};
