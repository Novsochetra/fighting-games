import { laid, plate, standing } from './beng-mealea-layers.js';

// the evening over a sea of trees in golden mist, the great heap far off in it: the lower trees are the nearer
// ones, and go by faster
export const ROOFS_SCENE = {
  plate: plate('roofs-sky', { parallax: 0, shiftX: 0 }),
  // no wash: the glow of the low sun is in the sky's own picture
  grade: {},
  layers: [laid('roofs-trees', 0.15, -60), standing('roofs-tops', 0.32, -100)],
  fronts: [],
};
