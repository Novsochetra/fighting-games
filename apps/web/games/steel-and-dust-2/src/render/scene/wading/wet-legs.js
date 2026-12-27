import { BOAT_KINDS } from '../../../data/boats.js';
import { pictureFrame } from '../boat-frames.js';

// how far past the water its legs have dried
const DRIES = 150;

// a beast's legs are dark to where the water came, from the pool's near end on: a picture of only that part of its walk
// (`wets` on the picture of its body), laid over it
export function drawWetLegs({ context, pool }, { boat, cameraX, tick, fx }) {
  const { under = [], density, gait } = BOAT_KINDS[boat.kind];
  const body = under.find(({ wets }) => wets);
  const image = fx?.[body?.wets.name]?.image;
  if (!image?.width || boat.x > cameraX + pool.right + DRIES) {
    return;
  }

  const width = body.frameWidth;
  const frame = pictureFrame(body, { boat, gait, tick });
  const x = Math.round(boat.x * density) / density - body.deckLeft / density - cameraX;
  const y = boat.y + body.wets.row / density - body.topY / density;
  const skipped = Math.max(0, Math.ceil((pool.left - x) * density));
  const shown = width - skipped;
  const height = Math.min(image.height, (pool.row - y) * density);
  if (shown > 0) {
    context.drawImage(
      image,
      ...[frame * width + skipped, 0, shown, height],
      ...[x + skipped / density, y, shown / density, height / density],
    );
  }
}
