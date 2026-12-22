// shade and lamplight on a zone's laid stone (render/tiles/stone-light.js): walls, ground and still
// dressing alone, never the air between them. `x` counts from the zone's left wall, rises from the road

// `alphas` are its strengths from left to right; it fades in over `ends` at its two sides, `brow`
// under its top and `foot` over its bottom, each fade ragged, and 0 where it goes on into another; with
// `onWall` it lies on the back walls and what stands `'behind'`, and the piers before them stay lit
export const shadeOn = ([from, to], [topRise, bottomRise], alphas, fades = {}) => ({
  ...{ kind: 'shade', color: 'stone', from, to, topRise, bottomRise },
  ...{ alphas: [alphas].flat(), ...fades },
});

// how high over its foot each lamp's flame is, and how far its light goes
const LAMPS = {
  torch: { up: 38, reach: 50 },
  brazier: { up: 22, reach: 56 },
  candles: { up: 12, reach: 42 },
  candle: { up: 9, reach: 30 },
  'oil-lamp': { up: 14, reach: 38 },
  'lantern-post': { up: 27, reach: 44 },
  // these two hang on a wall: `rise` is their picture's foot, and no floor is under them
  niche: { up: 6, reach: 40, hung: true },
  lantern: { up: 7, reach: 46, hung: true },
};

// the light of the lamp `name` standing at `at` on a floor `rise` high: `strength` 1 in the dark,
// about 0.5 in the sun
export function lampOn(name, at, rise, { reach, strength = 0.9, floorRise } = {}) {
  const lamp = LAMPS[name];

  return {
    ...{ kind: 'lamp', color: 'lamp', at, rise: rise + lamp.up, strength },
    ...{ reach: reach ?? lamp.reach, floorRise: floorRise ?? (lamp.hung ? null : rise) },
  };
}
