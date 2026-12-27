import { FX_SPRITES, WORLD_SIZE } from '../../data/fx-sprites.js';
import { clamp } from '../../lib/math.js';
import { STEP_UP } from '../../sim/stage/terrain.js';
import { floorLevels } from './floor-levels.js';
import { drawFxFrame } from './fx-sheets.js';

const WIDTHS = 3;
const GROWS_OVER = 130;

// 0 while the stone is far up, 2 as it comes down on the spot
function markWidth(fall) {
  return Math.floor(clamp(1 - fall / GROWS_OVER, 0, 0.99) * WIDTHS);
}

// the shade of a falling stone, a rim blinking round it, on the ledge or the water it will hit and no wider than that
export function drawLandingMark(painter, rock, sheets, { surfaceAt }) {
  const x = Math.round(rock.x);
  const half = FX_SPRITES.pkMark.anchorX;
  const near = surfaceAt(x, Math.min(rock.y, rock.floor));
  const level = (column) => surfaceAt(column, near - STEP_UP);
  const frame = markWidth(near - rock.y) * 2 + ((rock.time >> 2) & 1);
  const { context } = painter;
  for (const { from, to, y } of floorLevels(level, { from: x - half, to: x + half + 1, near })) {
    context.save();
    context.beginPath();
    context.rect(
      from,
      y - FX_SPRITES.pkMark.frameHeight,
      to - from,
      2 * FX_SPRITES.pkMark.frameHeight,
    );
    context.clip();
    drawFxFrame(painter, sheets, { name: 'pkMark', frame, x, y, scale: WORLD_SIZE });
    context.restore();
  }
}
