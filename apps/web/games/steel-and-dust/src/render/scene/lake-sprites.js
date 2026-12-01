import { LAKE_SPRITES } from '../../data/lake-sprites.js';

const DIRECTORY = 'assets/sprites/lake/';

export function loadLakeSprites({ createImage, baseUrl }) {
  const sheets = { images: {}, ready: {} };
  for (const [name, sprite] of Object.entries(LAKE_SPRITES)) {
    const image = createImage();
    image.onload = () => {
      sheets.ready[name] = true;
    };
    image.src = `${baseUrl}${DIRECTORY}${sprite.file}`;
    sheets.images[name] = image;
  }

  return sheets;
}

export function drawLakeFrame(context, sheets, { name, frame = 0, x, y, facing = 1 }) {
  if (!sheets?.ready[name]) {
    return;
  }

  const { frameWidth, frameHeight, anchorX, anchorY } = LAKE_SPRITES[name];
  const left = Math.round(x) - (facing < 0 ? frameWidth - 1 - anchorX : anchorX);
  const top = Math.round(y) - anchorY;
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
      frameWidth,
      frameHeight,
    );
    return;
  }

  context.save();
  context.translate(left + frameWidth, top);
  context.scale(-1, 1);
  context.drawImage(
    image,
    frame * frameWidth,
    0,
    frameWidth,
    frameHeight,
    0,
    0,
    frameWidth,
    frameHeight,
  );
  context.restore();
}

export function lakeSpriteOnScreen(name, x, cameraX, viewWidth) {
  const { frameWidth } = LAKE_SPRITES[name];

  return x + frameWidth > cameraX && x - frameWidth < cameraX + viewWidth;
}
