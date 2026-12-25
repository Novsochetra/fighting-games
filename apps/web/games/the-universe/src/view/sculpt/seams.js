import { SEAM } from '../../art/model-colors.js';
import { band } from './shapes.js';
import { spotOn } from './skins.js';
import { between } from './vectors.js';

const WIDTH = 0.0065;

export function seam(clay, spots, { isClosed = false, width = WIDTH } = {}) {
  clay.paint('cloth', SEAM);
  band(
    clay,
    spots,
    [
      [-width / 2, width * 0.19],
      [width / 2, width * 0.19],
    ],
    { isClosed },
  );
  clay.paint('cloth');
}

export const around = (skin, height, steps = 20) =>
  between(0, 1, steps)
    .slice(0, -1)
    .map((turn) => spotOn(skin, turn, height));

export const along = (skin, points) => points.map(([turn, height]) => spotOn(skin, turn, height));
