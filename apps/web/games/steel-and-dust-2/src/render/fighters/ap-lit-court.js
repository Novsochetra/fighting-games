import { AP_COLORS } from '../../art/ap-colors.js';
import { drawGlow } from '../scene/lure-stamps.js';

// the court painted twice in her light, with it to the left of every stone and to the right
// (concepts/stages/beng-mealea/scripts/bm_scene_sanctuary_relit.py)
const FROM_LEFT = 'heap-hers-left';
const FROM_RIGHT = 'heap-hers-right';
const ROUND = { width: 232, height: 196 };
const SHAPE = {
  ...ROUND,
  power: 0.5,
  loose: true,
  ramp: [AP_COLORS.white],
  blend: 'copy',
  alpha: 1,
};
// one small canvas a view, on which the round is cut out of those pictures
const cutouts = new WeakMap();

function cutoutOf(stamps) {
  if (!cutouts.has(stamps)) {
    const canvas = stamps.createCanvas(ROUND.width, ROUND.height);
    const context = canvas.getContext('2d');
    cutouts.set(stamps, { canvas, context });
  }

  return cutouts.get(stamps);
}

function keepInside(context, image, { from, x, y }) {
  context.save();
  context.beginPath();
  context.rect(from, 0, ROUND.width / 2, ROUND.height);
  context.clip();
  context.globalCompositeOperation = 'source-in';
  context.drawImage(image, x, y);
  context.restore();
}

// what is right of her has her light on its left, and the other way about. `x` and `y` are her place in
// the court; false while there is no picture of it, so the light can be laid on as a glow
export function drawLitCourt(painter, sprites, { x, y, left, alpha }) {
  const [fromLeft, fromRight] = [sprites?.[FROM_LEFT], sprites?.[FROM_RIGHT]];
  if (!painter.stamps || !fromLeft?.ready || !fromRight?.ready) {
    return false;
  }

  const { canvas, context } = cutoutOf(painter.stamps);
  const [halfWide, halfTall] = [ROUND.width / 2, ROUND.height / 2];
  const corner = { x: Math.round(x) - halfWide, y: Math.round(y) - halfTall };
  drawGlow({ ...painter, context }, { name: 'ap-round', ...SHAPE, x: halfWide, y: halfTall });
  keepInside(context, fromRight.image, { from: 0, x: -corner.x, y: -corner.y });
  keepInside(context, fromLeft.image, { from: halfWide, x: -corner.x, y: -corner.y });

  painter.context.save();
  painter.context.imageSmoothingEnabled = false;
  painter.context.globalAlpha = alpha;
  painter.context.drawImage(canvas, left + corner.x, corner.y);
  painter.context.restore();

  return true;
}
