// the light of each stretch of the lake, laid over the scenery and under all that is on the water
// (np_gallop_light.py): silver mist in the drowned grove, gold over the lotus field and before the
// island. By field: its picture and how strong. `ease` is the way it takes to come and to go, `pace`
// how much of the way it goes by with, `past` how far beyond the lake its scene ends
export const LIGHT = {
  ofField: {
    forest: ['npLightSilver', 1],
    lotus: ['npLightGold', 1],
    island: ['npLightGold', 0.6],
  },
  ...{ ease: 190, pace: 0.12, y: 40, past: 146 },
};

export const GALLOP_LIGHT_SPRITES = {
  npLightSilver: {
    file: 'np-light-silver.png',
    frameWidth: 384,
    frameHeight: 152,
    anchorX: 0,
    anchorY: 0,
  },
  npLightGold: {
    file: 'np-light-gold.png',
    frameWidth: 384,
    frameHeight: 152,
    anchorX: 0,
    anchorY: 0,
  },
};
