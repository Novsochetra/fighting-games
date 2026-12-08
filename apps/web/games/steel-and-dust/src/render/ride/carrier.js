import { isDrawable } from './ride-art.js';

// a carrier shows its lit picture while it waits for the heroes, or its own
const pictureOf = (carrier, { lit }) =>
  lit && isDrawable(carrier.lit) ? carrier.lit : carrier.picture;

// a hanging carrier's ropes run from their foot on it up off the top of the screen
function drawRopes(painter, { carrier, left, footY, skyY, colors }) {
  for (const offset of carrier.ropes ?? []) {
    const x = left + offset;
    painter.use(colors.ropeEdge).rect(x - 1, skyY, 3, footY - skyY);
    painter.use(colors.rope).rect(x, skyY, 1, footY - skyY);
  }
}

// the carrier sits centred on its spot, its deck (`top`, the picture's row the heroes stand on)
// on the floor; `skyY` is the top of the screen in the same rows
export function drawCarrier(painter, { carrier, spot, look, colors }) {
  const piece = pictureOf(carrier, look);
  if (!isDrawable(piece)) {
    return;
  }

  const { image } = piece;
  const left = Math.round(spot.x + (spot.width - image.width) / 2);
  const topY = spot.floor - (carrier.top ?? 0);

  // the ropes end just inside the top of the carrier's picture, where its knot or its rings are
  drawRopes(painter, { carrier, left, footY: topY + 2, skyY: look.skyY, colors });

  painter.context.drawImage(image, left, topY);
}
