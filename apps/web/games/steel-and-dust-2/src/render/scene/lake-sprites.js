import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { filesIn, loadSheets } from '../load-sheets.js';

const DIRECTORY = 'assets/sprites/lake/';

export const loadLakeSprites = (loaders) => loadSheets(loaders, filesIn(DIRECTORY, LAKE_SPRITES));

export function drawLakeFrame(context, sheets, { name, frame = 0, x, y, facing = 1 }) {
  if (!sheets?.ready[name]) {
    return;
  }

  const { frameWidth, frameHeight, anchorX, anchorY, density = 1 } = LAKE_SPRITES[name];
  const width = frameWidth / density;
  const height = frameHeight / density;
  const left = Math.round(x) - (facing < 0 ? width - 1 - anchorX / density : anchorX / density);
  const top = Math.round(y) - anchorY / density;
  const image = sheets.images[name];
  if (facing >= 0) {
    context.drawImage(
      image,
      frame * frameWidth,
      0,
      frameWidth,
      frameHeight,
      left,
      top,
      width,
      height,
    );
    return;
  }

  context.save();
  context.translate(left + width, top);
  context.scale(-1, 1);
  context.drawImage(image, frame * frameWidth, 0, frameWidth, frameHeight, 0, 0, width, height);
  context.restore();
}

export function lakeSpriteOnScreen(name, x, cameraX, viewWidth) {
  const { frameWidth, density = 1 } = LAKE_SPRITES[name];
  const width = frameWidth / density;

  return x + width > cameraX && x - width < cameraX + viewWidth;
}
