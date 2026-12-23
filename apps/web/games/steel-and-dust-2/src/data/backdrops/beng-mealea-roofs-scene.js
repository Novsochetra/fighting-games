import { laid, plate, standing } from './beng-mealea-layers.js';

const FRONT = 1.25;

// a dark piece of the front plane: where on the screen its left edge stands as the camera's own stands
// that far into the zone
const before = (name, screen, camera, extra) =>
  standing(name, FRONT, Math.round(screen + camera * FRONT), extra);

// what of a layer moves in the wind: its rows from `y` down, on each beat, over the still rest of it
const wind = (name, y, period, x = 0) => ({ name: `${name}-wind`, frames: 3, period, x, y });
const FOREST = { parallax: 0.3, shift: -210, half: 500, period: 23 };
const forest = (name, y, along) =>
  laid(name, FOREST.parallax, FOREST.shift + along, { flow: wind(name, y, FOREST.period) });

// late sun low on the left over a sea of treetops, the great heap ahead: the nearer, the warmer
export const ROOFS_SCENE = {
  plate: plate('roofs-sky'),
  // no wash: the glow round the sun is in the sky's own picture, as a wash showed as upright bars on it
  grade: {},
  layers: [
    laid('roofs-clouds', 0.05, -40, { drift: 0.045 }),
    laid('roofs-heap', 0.1, -70, { flow: wind('roofs-heap', 34, 31) }),
    laid('roofs-haze', 0.16, 0, { drift: 0.05 }),
    forest('roofs-forest-west', 53, 0),
    forest('roofs-forest-east', 57, FOREST.half),
    laid('roofs-crowns', 0.5, -280, { flow: wind('roofs-crowns', 130, 19, 520) }),
  ],
  fronts: [
    before('roofs-front-branch', 40, -20, { bob: 1 }),
    before('roofs-front-tip', 300, 460, { bob: 1 }),
    // before the first gallery, which nobody can walk into
    before('roofs-front-gable', 24, 0),
  ],
};
