import { ROAD_AIR } from './preah-khan-road-air.js';

// in columns from the zone's left wall: noon is held to the locked screen before the timber gate, then the same land turns
// golden, and then into the lake's afternoon
const GATE = 852;
const EVENING = [866, 946];
// its heap of cloud is gone before the lake's sun is seen through it
const CLOUD_GONE = [946, 976];
const LAKES_HOUR = [976, 1066];

const FAR = { name: 'road/painted-far', parallax: 0.06 };

// the plate's own picture once more in its place, before whatever the lake has there already. From the gate on the lake's
// sky and trees lie whole under it, so the light turns over the whole screen at once and no line between the two is seen
const land = (own) => ({
  ...FAR,
  ...{ shiftX: -21, anchor: 'zone', once: true, fade: false, uncut: true, order: 0.95 },
  ...own,
});

export const ROAD_SCENE = {
  plate: { ...FAR, shiftX: 20 },
  layers: [
    land({ fadeOut: [EVENING[1], EVENING[1] + 1] }),
    land({
      name: 'road/painted-far-late',
      fadeIn: EVENING,
      fadeOut: [CLOUD_GONE[1], CLOUD_GONE[1] + 1],
    }),
    land({ name: 'road/painted-far-last', fadeIn: CLOUD_GONE, fadeOut: LAKES_HOUR }),
  ],
  fronts: [],
  ambient: ROAD_AIR,
  airBlend: 160,
  ...{ cutAt: GATE, skyTurn: [GATE, GATE + 1] },
};
