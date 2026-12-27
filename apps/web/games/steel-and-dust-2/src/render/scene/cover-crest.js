import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { drawPiece } from './cover-stir.js';

export const isBehindCrest = (game, fighter) =>
  (game.covers ?? []).some(({ crest, leaper }) => crest && leaper === fighter);

// a cart is open under its load, so a raider behind one shows over the load and past its ends, never through the wheel
function clipToCrest(context, { x, y, halfWidth, crest }) {
  context.beginPath();
  context.rect(x - VIEW_WIDTH, 0, VIEW_WIDTH * 2, y - crest);
  context.rect(x - VIEW_WIDTH, 0, VIEW_WIDTH - halfWidth, VIEW_HEIGHT);
  context.rect(x + halfWidth, 0, VIEW_WIDTH, VIEW_HEIGHT);
  context.clip();
}

export function drawLeapsBehind(painter, { game, tiles, mission, drawRaider }) {
  const { context } = painter;

  for (const [index, cover] of (game.covers ?? []).entries()) {
    if (cover.crest && cover.leaper) {
      context.save();
      clipToCrest(context, cover);
      drawRaider(cover.leaper);
      context.restore();

      drawPiece(context, tiles?.dress[mission.covers[index].piece], cover);
    }
  }
}
