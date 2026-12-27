import { CALM_AIR, COURT_AIR, STORM_AIR, SUN_IN_THE_HOLE } from './preah-khan-court-air.js';

// `shiftX`: where a layer's left edge stands on the screen with the camera at the zone's left wall
const layer = (name, parallax, shiftX, own) => ({
  ...{ name: `court/${name}`, parallax, shiftX, anchor: 'zone', once: true, fade: true },
  ...own,
});

const plate = (name) => ({ name: `court/${name}`, parallax: 0.03, shiftX: -110 });

// a few torn streaks of the painted storm that go by over it
const STREAKS = layer('storm-streaks', 0.03, -110, { drift: -0.07, order: 0.03 });

// the wood far off stands at the foot of the hole and goes by behind it on the way in; the near one with the high tree
// keeps to the gap beside the rest house, so it is as slow to leave it as the wall's own broken end
const FAR_WOOD = layer('far-wood', 0.3, 162);
const NEAR_WOOD = layer('far-fields', 0.9, 238);

// he is calm: the wind lets go, and it is the clear evening of the great wall again
const EVENING = {
  plate: plate('calm-evening'),
  grade: { multiply: ['clearWash', 0.06] },
  fade: 200,
  airIn: 90,
  quench: ['stormStreaks', 'leaves', SUN_IN_THE_HOLE],
  // the plate has a wood of its own at the foot of the hole
  clears: [STREAKS.name, FAR_WOOD.name],
};

export const COURT_SCENE = {
  plate: plate('storm-evening'),
  // the fight's screen has its light in its own paint: only his storm darkens it
  grade: {
    phaseTwo: {
      multiply: ['stormDeep', 0.34],
      sun: ['dullCoin', 0.16],
      sunAt: 103,
      clearsAtBow: true,
    },
  },
  // the great wall he comes out of is dressing: he lands before it, and steps into it at the end
  layers: [STREAKS, FAR_WOOD, NEAR_WOOD],
  fronts: [],
  bossRim: { color: 'sunRim', sun: 276 },
  ambient: COURT_AIR,
  phaseTwo: STORM_AIR,
  afterBoss: CALM_AIR,
  daybreak: EVENING,
};
