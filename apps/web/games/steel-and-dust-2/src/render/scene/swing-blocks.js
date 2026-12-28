import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { SWING_BLOCK } from '../../data/swing-blocks.js';
import { clamp } from '../../lib/math.js';
import { swingAngle, swingPhase } from '../../sim/hazards/swing-block-beat.js';

const { back, haul, length, halfWidth, pulley } = SWING_BLOCK;
const REACH = Math.round(Math.sin((back * Math.PI) / 180) * length + halfWidth);

// red and blinking, like every danger of the game
function drawMark(painter, block, tick) {
  const { phase, at } = swingPhase(block.time);
  if (phase !== 'haul') {
    return;
  }

  const blink = (tick >> 2) & 1 ? 1 : 0.55;
  painter.alpha(0.25 + 0.4 * (at / haul) * blink);
  painter.use(COLORS.red).rect(block.x - REACH, block.y - 1, REACH * 2, 5);
  painter.use(FX_COLORS.dangerLight).rect(block.x - REACH, block.y - 1, REACH * 2, 1);
  painter.alpha(1);
}

// the piece's frames are the stone at even turns from all the way left to all the way right, each
// with its pulley at the middle of its first row
function drawStone(context, art, block) {
  const last = art.frames.length - 1;
  const turn = Math.round(((swingAngle(block.time) + back) / (back * 2)) * last);
  const frame = art.frames[clamp(turn, 0, last)];

  if (frame?.ready) {
    context.drawImage(frame.image, block.x - frame.image.width / 2, block.y - pulley);
  }
}

export function drawSwingBlocks(painter, { game, backdrop, cameraX }) {
  for (const block of game.swingBlocks) {
    if (block.x > cameraX - REACH && block.x < cameraX + VIEW_WIDTH + REACH) {
      const art = backdrop?.tiles?.dress?.[block.piece];
      drawMark(painter, block, game.tickCount);
      if (art) {
        drawStone(painter.context, art, block);
      }
    }
  }
}
