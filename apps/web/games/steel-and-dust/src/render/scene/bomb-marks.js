import { LAKE_COLORS } from '../../art/lake-colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { LAKE } from '../../data/boats.js';
import { GYRO } from '../../data/lake-hazards.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { floorUnderBomb } from '../../sim/hazards/gyro-bombs.js';

const WARN_ROWS = 40;
// the ring is painted from above: squashed to this many rows it lies flat on the deck
const RING_ROWS = 10;

// the ring is light painted on black, so it is added on
function drawRing(context, sheets, { bomb, floor, closeness }) {
  if (!sheets?.ready.bombRing) {
    return;
  }

  const frame = Math.min(2, Math.floor(closeness * 3));
  const { frameWidth, frameHeight } = LAKE_SPRITES.bombRing;

  context.save();
  context.globalCompositeOperation = 'lighter';
  context.globalAlpha = 0.5 + 0.5 * closeness;
  context.drawImage(
    sheets.images.bombRing,
    frame * frameWidth,
    0,
    frameWidth,
    frameHeight,
    Math.round(bomb.x - frameWidth / 2),
    floor - RING_ROWS / 2 - 1,
    frameWidth,
    RING_ROWS,
  );
  context.restore();
}

// the decks are dark wood at night, so the bomb's mark is a red glow round its shadow, growing
// as the bomb falls and blinking once it is close
function drawShadow(painter, { bomb, floor, closeness, tick }) {
  const half = Math.round(4 + 10 * closeness);
  const blink = floor - bomb.y < WARN_ROWS && (tick >> 2) & 1;

  painter.alpha(blink ? 0.85 : 0.3 + 0.4 * closeness);
  painter.use(FX_COLORS.telegraph).rect(bomb.x - half, floor - 2, half * 2, 3);
  painter.use(FX_COLORS.dangerLight).rect(bomb.x - half + 2, floor - 3, half * 2 - 4, 1);
  painter.alpha(0.6);
  painter.use(LAKE_COLORS.bombShadow).rect(bomb.x - half / 2, floor - 2, half, 2);
  painter.alpha(1);
}

export function drawBombMarks(painter, { game, raid, sheets }) {
  for (const bomb of raid.bombs) {
    const floor = floorUnderBomb(game, bomb);
    if (!bomb.batted && floor < LAKE.level) {
      const closeness = Math.min(1, Math.max(0, 1 - (floor - bomb.y) / (floor - GYRO.y)));
      drawShadow(painter, { bomb, floor, closeness, tick: game.tickCount });
      drawRing(painter.context, sheets, { bomb, floor, closeness });
    }
  }
}
