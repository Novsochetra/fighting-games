const frames = (name, order) => order.map((frame) => `dress/village/${name}-${frame}`);

// what the storm moves on the village's roofs and stalls, laid over the decks they are painted on: the
// awning's cloth, the eave's long straws and its gourds, the hearth's smoke torn off the ridge, the
// pumpkin vine on the headman's tiles; and the duck in its door, which a deck has no frames for
export const VILLAGE_WIND = [
  { frames: frames('awning', [0, 1, 2, 3]), x: 190, y: 78, period: 7 },
  { frames: frames('eave-straws', [0, 1, 2, 1, 2, 1]), x: 461, y: 101, period: 11 },
  { frames: frames('roof-gourds', [0, 1]), x: 536, y: 84, period: 26 },
  { frames: frames('hearth-smoke', [0, 1, 2, 3, 4, 5, 6, 7]), x: 525, y: 28, period: 7 },
  { frames: frames('headman-vine', [0, 0, 1, 2, 1, 2, 1, 0]), x: 962, y: 3, period: 10 },
  { frames: frames('door-duck', [0, 0, 0, 0, 1, 1, 0, 0, 2, 0, 2, 0]), x: 340, y: 169, period: 19 },
];

export const VILLAGE_WIND_FX = [...new Set(VILLAGE_WIND.flatMap(({ frames: names }) => names))];
