import { laid, plate, standing } from './beng-mealea-layers.js';

// the wall of the gallery's end, whose door he climbs to, stands before the road from the floor to the top of
// the screen: the forest stops behind it, and the evening over the roofs starts there
const END_WALL = 1131;

// late morning in the shade of a giant forest, no sky: misty air between far trunks, the ones he walks among
// in the same mist, and the leaves over it all
export const FIELD_SCENE = {
  cutAt: END_WALL,
  cutFades: true,
  plate: plate('field-air', { shiftX: -14 }),
  grade: { multiply: ['noon', 0.06], sun: ['noonRim', 0.06, 'left'] },
  layers: [
    laid('field-far', 0.4, -177),
    standing('field-giants', 0.6, -265),
    standing('field-roof', 0.75, -331),
  ],
  fronts: [],
};
