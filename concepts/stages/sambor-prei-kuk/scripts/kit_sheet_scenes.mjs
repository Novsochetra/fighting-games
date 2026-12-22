// each kit with the one it meets on the road, and what stands behind it: [file, row, alpha]
import { SAMBOR_PREI_KUK as THEME } from '../../../../apps/web/games/steel-and-dust-2/src/art/painted-themes/sambor-prei-kuk.js';
import { SAMBOR_PREI_KUK_KITS as KITS } from '../../../../apps/web/games/steel-and-dust-2/src/data/backdrops/sambor-prei-kuk-kits.js';

const SCENERY = {
  'sp-forest': ['sp-moat', ['back-forest.png', 0], ['forest-far.png', 0], ['forest-mid.png', 0]],
  'sp-moat': ['sp-forest', ['back-moat.png', 0], ['moat-far.png', 0], ['moat-mid.png', 0]],
  'sp-ravine': ['sp-fig', ['back-noon.png', 0], ['ravine-far.png', 0], ['ravine-near.png', 0]],
  'sp-fig': ['sp-terrace', ['back-fig.png', 0], ['fig-far.png', 0], ['fig-mid.png', 0]],
  'sp-dig': ['sp-fig', ['back-dig.png', 0]],
  'sp-terrace': ['sp-moat', ['back-noon.png', 0], ['terrace-mid.png', 0]],
  'sp-ravine-bed': ['sp-ravine', ['back-noon.png', 0], ['ravine-back.png', 0]],
};

const shades = THEME.ground.kitShades;

const kitOf = (name) => {
  const { shade, ...shading } = KITS.find((kit) => kit.name === name) ?? {};

  return { name, shading: { depthShade: 1, ...shading }, shade: shades[shade], shades };
};

export const SCENES = Object.fromEntries(
  Object.entries(SCENERY).map(([name, [other, ...scenery]]) => [
    name,
    { kits: [name, other].map(kitOf), scenery },
  ]),
);
