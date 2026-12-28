import { RENDER_SCALE } from '../../../config.js';
import { PROP_SPRITES } from '../../../data/prop-sprites.js';
import { hasOwn } from '../../../lib/objects.js';
import { loadGatePicture } from './bc-gate.js';
import { filesIn, loadSheets } from '../../load-sheets.js';

const DIRECTORY = 'assets/sprites/props/';

export const loadPropSprites = (loaders) => ({
  ...loadSheets(loaders, filesIn(DIRECTORY, PROP_SPRITES)),
  gate: loadGatePicture(loaders),
});

export function isSpriteProp(kind) {
  return hasOwn(PROP_SPRITES, kind);
}

export function drawPropSprite(painter, sheets, { kind, x, y }) {
  if (!sheets.ready[kind]) {
    return;
  }

  const { feetX, feetY } = PROP_SPRITES[kind];
  const image = sheets.images[kind];
  painter.context.drawImage(
    image,
    Math.round(x - feetX / RENDER_SCALE),
    Math.round(y - feetY / RENDER_SCALE),
    image.width / RENDER_SCALE,
    image.height / RENDER_SCALE,
  );
}
