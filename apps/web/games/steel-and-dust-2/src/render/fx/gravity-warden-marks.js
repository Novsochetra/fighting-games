import { GRAVITY_WARDEN_COLORS } from '../../art/warden-colors.js';
import { PIXEL, ellipseRows, fillRows, fineRect, ringRows } from './fine-pixels.js';

const DEEP = 4;
const UNDER = 1.5;
const SOON = 0.72;
const POSTS = 6;
const FILL = 0.3;

// a ring of light on the floor where a blow will come down: the light in it fills from the middle out as the
// time runs out (`share`), and in the last of it the whole mark blinks
export function drawFloorMark({ context }, { x, floor, half, share, tick }) {
  const { shade, light, glow, heart, ember } = GRAVITY_WARDEN_COLORS;
  const y = floor + UNDER;
  const isBright = share <= SOON || (tick >> 1) % 2 === 0;
  context.globalAlpha = FILL + 0.25;
  context.fillStyle = shade;
  fillRows(context, { x, y, rows: ellipseRows(half + 1, DEEP + 1) });

  context.globalAlpha = FILL + share * FILL;
  context.fillStyle = ember;
  fillRows(context, { x, y, rows: ellipseRows(half * share, DEEP * share) });

  context.globalAlpha = 1;
  context.fillStyle = isBright ? glow : ember;
  fillRows(context, { x, y, rows: ringRows(half, DEEP, 2) });

  context.fillStyle = isBright ? heart : light;
  for (const side of [-1, 1]) {
    const left = side < 0 ? x - half : x + half - PIXEL * 2;
    fineRect(context, { x: left, y: y - POSTS, width: PIXEL * 2, height: POSTS });
  }
}
