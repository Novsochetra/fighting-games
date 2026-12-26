// how a basin's water (data/missions/basins.js) goes from one of its levels to the next: rows a tick,
// how much of a change is heard, and how often it stirs while it moves
export const BASIN = {
  pace: 0.3,
  heardFrom: 8,
  heardAt: 0.6,
  stirEvery: 11,
  // a body is set down no further off than this, whatever stands on the screen's edge
  reach: 320,
};
