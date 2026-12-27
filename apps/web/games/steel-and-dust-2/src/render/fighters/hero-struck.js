import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { PIXEL } from '../fx/fine-pixels.js';
import { drawHeroFrame } from './hero-sprites.js';

const LIGHTS = { [COLORS.white]: FX_COLORS.shadeWhite, [COLORS.gold]: FX_COLORS.shadeGold };
const SIDES = [
  [-PIXEL, 0],
  [PIXEL, 0],
  [0, -PIXEL],
  [0, PIXEL],
];

// a Shade is all but black, and light that lifts each tone by what it has would leave him as he was: he is
// raised out of the dark whole, his folds in steps of the light, and a dark line about him keeps his shape
export function drawStruckHero(painter, sheet, { tint, ...at }) {
  for (const [across, down] of SIDES) {
    const beside = { ...at, x: at.x + across, y: at.y + down };
    drawHeroFrame(painter, sheet, { ...beside, tint: FX_COLORS.shadeLine });
  }

  drawHeroFrame(painter, sheet, { ...at, tint: LIGHTS[tint], raised: true });
}
