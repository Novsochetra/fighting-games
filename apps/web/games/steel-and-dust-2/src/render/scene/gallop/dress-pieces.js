import { drawInTheLake } from './in-the-lake.js';

// a piece of the zone's dressing as it is now, and how many of its pixels go to one of the road's;
// the ones with frames play them
function pictureOf(pieces, name, tick) {
  const piece = pieces?.[name];
  const frame = piece?.frames?.length
    ? piece.frames[Math.floor(tick / piece.period) % piece.frames.length]
    : piece;

  return frame?.ready ? { image: frame.image, density: piece.density ?? 1 } : null;
}

const leftOf = ({ image, density }, x) => Math.round(x) - ((image.width / density) >> 1);

// held at the middle of its foot
export function drawPiece(context, pieces, { name, x, y, tick }) {
  const picture = pictureOf(pieces, name, tick);
  if (picture) {
    const { image, density } = picture;
    const [width, height] = [image.width / density, image.height / density];
    context.drawImage(image, leftOf(picture, x), y - height, width, height);
  }
}

export function drawPieceInTheLake(context, pieces, { name, x, ...place }) {
  const picture = pictureOf(pieces, name, place.tick);
  if (picture) {
    drawInTheLake(context, { ...picture, left: leftOf(picture, x), ...place });
  }
}
