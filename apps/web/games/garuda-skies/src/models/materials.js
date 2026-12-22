// The order of an aircraft's paint ramps, three tones each (see `art/aircraft.js`).
export const SKIN = {
  camo: 0,
  second: 1,
  dome: 2,
  canopy: 3,
  accent: 4,
  metal: 5,
  dark: 6,
  white: 7,
  glow: 8,
  plume: 9,
};

// Parts from 16 up stand proud of the hull and get a drawn seam against it.
export const PART = { hull: 1, wing: 3, tail: 5, fin: 16, canopy: 18, nozzle: 19, missile: 21 };

// The order of a world's prop ramps (see `art/worlds/`). Falling water paints itself.
export const STUFF = {
  stone: 0,
  stoneDark: 1,
  gold: 2,
  trunk: 3,
  leaf: 4,
  leafLight: 5,
  ice: 6,
  iceDeep: 7,
  snow: 8,
  rock: 9,
  rockDark: 10,
  wood: 11,
  cloth: 12,
  bloom: 13,
  roof: 14,
  fall: 15,
};
