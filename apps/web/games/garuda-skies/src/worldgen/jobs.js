import { clouds } from './clouds.js';
import { erode } from './erosion.js';
import { forest } from './forest.js';
import { grain } from './grain.js';
import { heights, peaks } from './levels.js';
import { outline } from './outline.js';
import { paint } from './paint.js';
import { paletteMatch } from './palette-match.js';
import { panorama } from './panorama.js';
import { RECIPES } from './recipes/index.js';
import { relief } from './relief.js';
import { scatter } from './scatter.js';
import { light, openness } from './shadow.js';
import { shore } from './shore.js';

const JOBS = {
  ping: () => ({}),
  outline,
  erode,
  relief,
  shore,
  forest,
  scatter,
  light,
  openness,
  peaks,
  heights,
  paint,
  clouds,
  panorama,
  grain,
  paletteMatch,
};

export const runJob = (name, { world, ...input }) =>
  JOBS[name]({ ...input, recipe: RECIPES[world] });
