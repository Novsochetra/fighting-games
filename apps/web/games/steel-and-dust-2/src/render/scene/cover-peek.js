import { FX_COLORS } from '../../art/fx-colors.js';
import { HIDE } from '../../data/ambush.js';
import { drawPiece, shakeOffset } from './cover-stir.js';

// how much of what he carries is over the edge: it goes up and down as he breathes, and he raises it
// as he gathers himself
const SHOWN = [7, 8, 9, 10, 10, 9, 8, 7];
const BREATH = 11;
const RAISED = 4;

function shownRows({ ready }, tick) {
  const breath = SHOWN[Math.floor(tick / BREATH) % SHOWN.length];

  return ready > 0 ? 10 + Math.min(RAISED, Math.floor(ready / 3)) : breath;
}

// a glint of four points on his steel, as fine as the sign itself
function drawGlint(context, { x, y, fine }) {
  context.fillStyle = FX_COLORS.coverGlint;
  context.fillRect(x - fine, y, fine * 3, fine);
  context.fillRect(x, y - fine, fine, fine * 3);
}

// his sign from behind the cover: the cover's own picture is laid over it again, so what shows is what
// is over the real edge of it. A sign may be drawn finer than the road is (`density` pictures' pixels to one of the road's)
export function drawPeek(painter, { cover, piece, frame, spot, tick, density = 1 }) {
  if (!frame?.ready || !piece?.ready) {
    return;
  }

  const { hider } = cover;
  const { image } = frame;
  const [width, height] = [image.width / density, image.height / density];
  const seed = Math.round(cover.x);
  const top = spot.top - Math.min(height, shownRows(hider, tick + seed));

  painter.context.drawImage(image, spot.x - Math.round(width / 2), top, width, height);
  if ((tick + seed) % HIDE.glintEvery < 3) {
    drawGlint(painter.context, { x: spot.x + 1, y: top + 1, fine: 1 / density });
  }

  const x = cover.x + (hider.ready > 0 ? shakeOffset(hider.ready) : 0);
  drawPiece(painter.context, piece, { x, y: cover.y });
}
