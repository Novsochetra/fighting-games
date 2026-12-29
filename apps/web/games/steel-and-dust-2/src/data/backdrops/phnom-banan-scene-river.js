import { RIVER_PLATE, dayLayers, glintsFrom, hillAt, shimmer } from './phnom-banan-scene-day.js';

// the camera of the first zone starts at the road's own start, 300 before its left wall
const LEAD = 300;
const standing = dayLayers('river', LEAD);

// from here the bridge's own hill stands in this one's place
const HANDED_ON = 932;

// what stands beyond the river gives way to the bridge's own far shore one plane after another, each in
// a few steps of the hero: two sets of trees half seen through each other look like ghosts
const gives = (camera) => ({ fade: false, fadeOut: [camera, camera + 40] });

// drawn by concepts/stages/phnom-banan/scripts/pb_zone_river_layers.py: a village and its landing at
// the start, open water behind the wheel, one stand of bamboo, and low bars where the hill is seen
export const RIVER_SCENE = {
  plate: { ...RIVER_PLATE, turnAt: [1130, 1190] },
  grade: { multiply: ['afternoon', 0.05], sun: ['paleGold', 0.07, 'left'] },
  layers: [
    glintsFrom(LEAD),
    hillAt(0, LEAD, { ...shimmer(112, 130), fadeOut: [HANDED_ON, HANDED_ON + 1] }),
    standing('far', 0.08, { ...shimmer(142, 120), ...gives(980) }),
    standing('shore', 0.25, {
      ...shimmer(154, 100),
      ...gives(960),
      stir: [[130, 74, 50, 48]],
    }),
    standing('standing', 0.55, {
      ...shimmer(182, 110),
      ...gives(940),
      stir: [
        [34, 34, 94, 76],
        [604, 20, 108, 92],
      ],
    }),
  ],
  fronts: [standing('reeds', 1.25)],
  ambient: [],
};
