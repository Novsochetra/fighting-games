import { VIEW_HEIGHT } from '../../config.js';
import { finishSteps } from '../../lib/steps.js';
import { groundAt } from '../../sim/stage/terrain.js';
import { stripBackSteps } from './strip-backs.js';
import { drawBack } from './tile-masses.js';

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

// a shade painted for a wall (`glaze`) lies on the stone behind it alone, never on the air beside it
function layPiece(context, { art, left, top }) {
  if (!art.glaze) {
    context.drawImage(art.image, left, top);

    return;
  }

  context.save();
  context.globalCompositeOperation = 'source-atop';
  context.drawImage(art.image, left, top);
  context.restore();
}

export const layPieces = (context, pieces) => pieces.forEach((piece) => layPiece(context, piece));

function* backSteps(context, behind) {
  if (behind.looks) {
    yield* stripBackSteps(context, behind);

    return;
  }

  const { stretch, tiles, shading } = behind;
  stretch.zone.tiles.backs.forEach((back) =>
    drawBack(context, stretch.kit, { back, textures: tiles.backs, shading }),
  );
}

export function* behindSteps(context, behind) {
  const { stretch, terrain, tiles, still } = behind;
  drawGapArt(context, { terrain, tiles, stretch });
  yield* backSteps(context, behind);
  yield;

  layPieces(
    context,
    still.filter((piece) => piece.behind),
  );
}

export const layBehind = (context, behind) => finishSteps(behindSteps(context, behind));
