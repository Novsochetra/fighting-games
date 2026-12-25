export const WARP = { width: 260, reach: 34 };
export const RAGGED = [
  { width: 38, reach: 11 },
  { width: 12, reach: 3 },
];
export const ROLL = { width: 15, reach: 0.45 };
export const HUB_REACH = 62;
export const CLIFF = { width: 13, share: 0.6 };
export const TALUS = { from: 8, width: 78 };
export const CUT_WIDTH = 17;
export const MOST_LINKS = 16;
export const CELLS = 48;
export const NOISE_KEYS = { warp: 510, ragged: 513, roll: 515 };

const WIDEST_HUB = 34;
export const INFLUENCE = WIDEST_HUB + TALUS.from + TALUS.width + RAGGED[0].reach + RAGGED[1].reach;

// how much of a ridge's own height counts for its weather, so green ridges stay green
export const RIDGE_WEATHER = 0.15;
