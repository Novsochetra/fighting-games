// A shoal is a loose handful, never a string of beads. Where each of its fish keeps: px behind the shoal's
// middle, rows under it, which of the painted kinds it is (0 a half-grown barb, 1 a small one, 2 a slim one), how
// many ticks after the first it turns, and the ticks of its own small rise and fall
const fishAt = ([behind, under, kind, late, beat]) => ({ behind, under, kind, late, beat });

const SHAPES = [
  [
    [0, 0, 0, 3, 61],
    [13, 7, 1, 4, 47],
    [-24, -4, 1, 1, 53],
    [45, 3, 0, 8, 71],
  ],
  [
    [0, 0, 2, 3, 67],
    [-11, 8, 1, 2, 43],
    [22, 6, 1, 5, 57],
    [-43, 2, 0, 0, 49],
  ],
  [
    [16, 0, 0, 5, 59],
    [25, -7, 1, 6, 45],
    [-20, 5, 0, 1, 73],
    [-38, -2, 1, 0, 51],
  ],
].map((shape) => shape.map(fishAt));

const RISE = 1.6;
const SWAY = 3.4;
// it falls back and comes on again slower than it rises and falls, so no gap stays as wide as it was
const SLOWER = 2.3;

export const placesOf = ({ shape = 0, count = 4 }) => SHAPES[shape].slice(0, count);

export const LATEST = 9;

export const keeping = ({ behind, under, beat }, tick) => ({
  x: SWAY * Math.sin(tick / (beat * SLOWER) + under) - behind,
  y: RISE * Math.sin(tick / beat + behind) + under,
});
