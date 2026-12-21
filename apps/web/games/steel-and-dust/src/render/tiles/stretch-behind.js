import { VIEW_HEIGHT } from '../../config.js';
import { groundAt } from '../../sim/stage/terrain.js';
import { drawBack } from './tile-masses.js';

// a picture as wide as the stretch, drawn on in the world's own columns
export function stretchCanvas(tiles, { from, to }, height) {
  const canvas = tiles.createCanvas(to - from, height);
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;
  context.translate(-from, 0);

  return { canvas, context };
}

// a gap open to the air may show its own picture of what is far below (a moat's `art`), its top on
// the bank, cut to the gap
function drawGapArt(context, { terrain, tiles, stretch }) {
  for (const gap of terrain.water ?? []) {
    const art = gap.art && tiles.dress[gap.art];
    if (art?.ready && gap.to > stretch.from && gap.from < stretch.to) {
      context.save();
      context.beginPath();
      context.rect(gap.from, 0, gap.to - gap.from, VIEW_HEIGHT);
      context.clip();

      context.drawImage(art.image, gap.from, groundAt(terrain, gap.from - 1));
      context.restore();
    }
  }
}

export const layPieces = (context, pieces) =>
  pieces.forEach(({ art, left, top }) => context.drawImage(art.image, left, top));

export function layBehind(context, { stretch, terrain, tiles, shading, still }) {
  drawGapArt(context, { terrain, tiles, stretch });
  stretch.zone.tiles.backs.forEach((back) =>
    drawBack(context, stretch.kit, { back, textures: tiles.backs, shading }),
  );

  layPieces(
    context,
    still.filter((piece) => piece.behind),
  );
}
