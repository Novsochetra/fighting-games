import { WALL_AIR } from './preah-khan-wall-air.js';
import { RIGHT_LAYERS } from './preah-khan-wall-right-pieces.js';

// `shiftX`: where a layer's left edge stands on the screen with the camera at the zone's left wall. The face
// tower beside the landing is the baray's, which does not fade
const layer = (name, parallax, shiftX, own) => ({
  ...{ name: `wall/${name}`, parallax, shiftX, anchor: 'zone', once: true, fade: true },
  ...own,
});

export const WALL_SCENE = {
  // the sky, the far shore and the dry fields are ChatGPT's own (`pk_wall_painted_far.py`), in the tones the
  // stones before them are painted in: no wash and no haze lies over them
  plate: { name: 'wall/painted-sky', parallax: 0.03, shiftX: -20 },
  layers: [
    layer('painted-shore', 0.12, -84, { ride: false }),
    layer('painted-plain', 0.2, -161, { ride: false }),
    ...RIGHT_LAYERS.map((far) => layer(...far)),
  ],
  // it comes in with the zone: on the landing before it the baray still stands
  fronts: [layer('front-open', 1.3, -400, { fade: false, uncut: true, fadeIn: [0, 40] })],
  ambient: WALL_AIR,
  // its right wall: a ride goes on from there, and this sky must not hang over what comes after it
  cutAt: 1452,
};
