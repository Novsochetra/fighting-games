import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

const FRAME_TICKS = 7;
// a strip's frames: the first raise it, the next turn it once, the last let it go (`pk_pixellab_devil.py`)
const [RISES, TURNS, GOES] = [4, 8, 4];
// how much of its way a devil takes to rise, and to sink again
const RISE = 0.14;

const swayOf = (tick, offset) => Math.sin(tick * 0.02 + offset) * 3;

function frameOf(share, tick) {
  if (share < RISE) {
    return Math.floor((share / RISE) * RISES);
  }

  if (share > 1 - RISE) {
    return RISES + TURNS + Math.min(GOES - 1, Math.floor(((share - 1 + RISE) / RISE) * GOES));
  }

  return RISES + (Math.floor(tick / FRAME_TICKS) % TURNS);
}

function drawDevil(painter, { size, x, y, frame, sprites }) {
  const name = `devil-${size}-${frame}`;
  const image = sprites?.[name]?.image;
  if (!image?.width) {
    return;
  }

  const left = Math.round(x - image.width / 2);
  if (left < VIEW_WIDTH && left + image.width > 0) {
    drawFx(painter, sprites, name, { x: left, y: y - image.height, blend: 'source-over' });
  }
}

// dust devils far off, painted, their feet on row `y`, that go by while the camera crosses a stretch of the zone
// (`camera`: its offsets from and to), from one column of the screen to another (`screen`): each is seen where the
// picture was made for it, and nowhere else. `size` names the picture, as `lake`
export function drawPassingDevils(painter, { devils, tick, cameraX, sprites }) {
  for (const { camera, screen, size = 'far', y } of devils) {
    const share = (cameraX - camera[0]) / (camera[1] - camera[0]);
    if (share >= 0 && share < 1) {
      const x = screen[0] + (screen[1] - screen[0]) * share + swayOf(tick, screen[0]);
      drawDevil(painter, { size, x, y, frame: frameOf(share, tick), sprites });
    }
  }
}
