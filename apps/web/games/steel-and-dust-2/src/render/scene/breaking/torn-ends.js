import { VIEW_WIDTH } from '../../../config.js';
import { drawLakeFrame, lakeSpriteOnScreen } from '../lake-sprites.js';

const WHIP = { frames: 3, ticks: 5 };
const SWAY = { frames: 4, ticks: 14 };

export function tornFrame(age) {
  const whipped = Math.floor(age / WHIP.ticks);

  return whipped < WHIP.frames
    ? whipped
    : WHIP.frames + (Math.floor(age / SWAY.ticks) % SWAY.frames);
}

// what hangs from the ends of a bridge of boards once they have dropped, on a road with a picture of it
export function drawTornEnds(context, sheets, { plank, name, tick, cameraX }) {
  const { x, y, look, state, fellAt = 0 } = plank;
  const down = state === 'falling' || state === 'gone';
  if (name && down && !look && lakeSpriteOnScreen(name, x, cameraX, VIEW_WIDTH)) {
    drawLakeFrame(context, sheets, { name, frame: tornFrame(tick - fellAt), x, y });
  }
}
