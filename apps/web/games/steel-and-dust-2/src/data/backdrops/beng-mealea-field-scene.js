import { far, laid, plate, standing } from './beng-mealea-layers.js';

// the end wall of the gallery he climbs at the end stands before the road: the forest stops behind it, and
// the evening over the roofs starts there. One last bough hangs over the line
const END_WALL = 1181;

// noon under a roof of leaves, no sky: gold air between pale trunks, the galleries he is going to, the
// giants he walks among, a dark thicket, and leaves over it all and close before the eye
export const FIELD_SCENE = {
  cutAt: END_WALL,
  cutFades: true,
  plate: plate('field-air', { shiftX: -14 }),
  grade: { multiply: ['noon', 0.06], sun: ['noonRim', 0.06, 'left'] },
  layers: [
    far('field-far', { shiftX: -55 }),
    standing('field-giants', 0.3, -134),
    // the noon's mist lies low between the giants and the thicket, and goes slowly by
    laid('field-mist', 0.45, -198, { once: false, drift: 0.07, offsetY: 128 }),
    standing('field-thicket', 0.55, -243),
    standing('field-roof', 0.7, -309, { bob: 1 }),
    standing('field-bough', 1, END_WALL - 76, { fade: false, uncut: true, order: 2, bob: 1 }),
  ],
  fronts: [
    laid('field-hang', 1.2, -40, { ride: false, bob: 1 }),
    laid('field-near', 1.3, -40, { ride: false }),
  ],
};
