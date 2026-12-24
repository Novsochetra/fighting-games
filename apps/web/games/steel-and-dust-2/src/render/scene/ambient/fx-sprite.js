import { FX_COLORS } from '../../../art/fx-colors.js';
import { loadBackdropImage } from '../backdrop-image.js';

const EDGE_OFFSETS = [
  [-1, 0],
  [1, 0],
  [0, -1],
  [0, 1],
];

// a picture named with its folder (`dress/duck-0`) comes from there: what stands about the road may
// swim or play in its air as well
export const fxPath = (folder, name) => `${folder}/${name.includes('/') ? '' : 'fx/'}${name}.png`;

export function loadFx(loaders, spec) {
  const names = spec.fx ?? [];

  return Object.fromEntries(
    names.map((name) => {
      const path = fxPath(spec.folder, name);

      return [name, Object.assign(loadBackdropImage(loaders, path), { loaders })];
    }),
  );
}

// a dark copy of a piece's shape, to edge it where it must read against a pale sky; made as it is
// first asked for, as few of a road's hundreds of pieces ever are
export function shadeFx(loaders, piece) {
  const { width, height } = piece.image;
  const edge = loaders.createCanvas(width, height);
  const context = edge.getContext('2d');
  context.drawImage(piece.image, 0, 0);
  context.globalCompositeOperation = 'source-in';
  context.fillStyle = FX_COLORS.fxEdge;
  context.fillRect(0, 0, width, height);
  piece.edge = edge;
}

function drawEdge(context, piece, { x, y, width, height, alpha }) {
  if (alpha && !piece.edge && piece.loaders) {
    shadeFx(piece.loaders, piece);
  }

  if (!alpha || !piece.edge) {
    return;
  }

  context.globalAlpha = alpha;
  for (const [dx, dy] of EDGE_OFFSETS) {
    context.drawImage(piece.edge, Math.round(x) + dx, Math.round(y) + dy, width, height);
  }
}

// a road's painted light (its backdrop's `fx`), added onto the picture unless it is laid on as it
// is (`blend`); false while the picture is missing, so the effect can draw its own stand-in
export function drawFx(painter, sprites, name, box) {
  const piece = sprites?.[name];
  if (!piece?.ready) {
    return false;
  }

  const { context } = painter;
  const { x, y, width = piece.image.width, height = piece.image.height } = box;
  context.save();
  context.imageSmoothingEnabled = false;
  if (box.flip) {
    context.translate(Math.round(x) * 2 + width, 0);
    context.scale(-1, 1);
  }

  drawEdge(context, piece, { x, y, width, height, alpha: box.edge });
  context.globalCompositeOperation = box.blend ?? 'lighter';
  context.globalAlpha = box.alpha ?? 1;

  const shown = box.shown ?? 1;
  const rows = Math.max(1, Math.round(piece.image.height * shown));
  const image = [piece.image, 0, 0, piece.image.width, rows];
  context.drawImage(...image, Math.round(x), Math.round(y), width, Math.round(height * shown));
  context.restore();

  return true;
}
