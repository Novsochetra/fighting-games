import { clamp } from '../../lib/math.js';
import { drawBoxStamped } from './box-stamp.js';
import { loudWords } from './loud-words.js';

const MAN = { half: 11, tall: 40 };
// a plate begins to clear with somebody this near, and shows this much of itself over him
const [NEAR, FAINT] = [8, 0.3];

function gapTo({ x, y, width, height }, { def, scale = 1, ...man }) {
  const aside = Math.abs(man.x - x - width / 2) - width / 2 - (def?.halfWidth ?? MAN.half) * scale;
  const over = Math.max(y - man.y, man.y - MAN.tall * scale - y - height);

  return Math.hypot(Math.max(0, aside), Math.max(0, over));
}

// how much of a plate shows: fighters are thrown and leap as high as the panels, and on a road whose words
// are `outlined` the plate they pass behind lets them be seen
export function plateShare(game, box) {
  if (!loudWords(game).outlined) {
    return 1;
  }

  const plate = { ...box, x: box.x + game.camera.x };
  const near = Math.min(NEAR, ...game.fighters.map((fighter) => gapTo(plate, fighter)));

  return FAINT + (1 - FAINT) * clamp(near / NEAR, 0, 1);
}

// a plate and what is written on it, `draw`n at that share; what is drawn next is whole again
export function drawClearing(painter, game, { box, draw }) {
  const share = plateShare(game, box);
  draw(share);
  if (share < 1) {
    painter.alpha(1);
  }
}

// a box laid down whole from its stamp clears as one
export function drawClearingBox(painter, game, stamp) {
  drawClearing(painter, game, {
    box: stamp.box,

    draw: (share) => {
      if (share < 1) {
        painter.alpha(share);
      }

      drawBoxStamped(painter, stamp);
    },
  });
}
