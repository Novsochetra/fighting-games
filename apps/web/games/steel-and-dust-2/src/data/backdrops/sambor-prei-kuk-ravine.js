import { birdsAcross, dustBack } from './sambor-prei-kuk-air.js';
import { front, landmark, plate } from './sambor-prei-kuk-layers.js';
import { lampsOf, lightAt } from './sambor-prei-kuk-lamps.js';
import { RAVINE_STIR } from './sambor-prei-kuk-ravine-air.js';
import { wideFar, wideRim } from './sambor-prei-kuk-wide-layers.js';

// far off on the gorge's mesa, the old city's highest roof, and in its doorway two amber eyes that look, shut
// and look again: painted into the layer, so whatever is nearer hides them
const FAR_ROOF = landmark('ravine-far-roof', 0.3, 211, {
  offsetY: 41,
  flow: { name: 'ravine-eyes', x: 9, y: 28, frames: 12, period: 26 },
});

// the candles left for the tower in the cavern under it, the raiders' lamps in the rims' hollows and
// the fire of their camp, which lights the wall over its bowl and not the bowl
const RAVINE_LAMPS = lampsOf([
  lightAt('ra-glow', [246, 148], 0.42, 0.12),
  lightAt('ra-glow-small', [236, 150], 0.4, 0.16),
  lightAt('ra-glow', [612, 134], 0.22, 0.1),
  lightAt('ra-glow-small', [614, 152], 0.4, 0.2),
  lightAt('ra-glow-flame', [664, 84], 0.55, 0.2),
  lightAt('ra-glow', [92, 146], 0.28, 0.14),
  lightAt('ra-glow', [720, 142], 0.34, 0.14),
]);

const RAVINE_AIR = [
  RAVINE_LAMPS,
  ...RAVINE_STIR,
  // a hornbill crosses the ravine now and then, high over the bed
  birdsAcross([{ from: -60, to: 1240, y: 74, speed: 0.9, every: 620, start: 120 }], 0.4),
];

export const RAVINE_SCENE = {
  plate: plate('back-ravine'),
  grade: { multiply: ['hot', 0.08], sun: ['sunGold', 0.16, 'left', 'round'] },
  layers: [
    wideFar('ravine-far'),
    // the gorge the ravine runs down into, seen past the rims and through every hole in them
    landmark('ravine-gorge', 0.3, -140, { offsetY: 44 }),
    FAR_ROOF,
    // where the road goes next: the fig ruin's tower, small on a low mesa of the same gorge
    landmark('ravine-fig-far', 0.3, 498, { offsetY: 38 }),
    wideRim('ravine-near', { ride: false }),
    // the ravine's own tower over the way out, near enough to fill the sky of the last screens
    landmark('ravine-prasat', 0.75, 666),
    dustBack(176, 0.14),
    // a window of light under the arch: the gorge's far end, which drifts a few pixels between its piers
    { ...landmark('ravine-arch-view', 0.97, 780, { offsetY: 132 }), fade: false },
    { ...landmark('ravine-rope-bridge', 1, 462), fade: false },
  ],
  fronts: [front('ravine-corners', { offsetY: 150, shiftX: -260 })],
  ambient: RAVINE_AIR,
  // it ends behind the great fig on the rim (`ra-exit-fig`, on this line), not by a cross-fade: gorge and
  // forest shone through each other there
  cutAt: 1304,
};
