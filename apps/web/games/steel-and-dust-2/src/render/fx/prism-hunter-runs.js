import { RENDER_SCALE } from '../../config.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { snap } from './fine-pixels.js';

const PIXEL = 1 / RENDER_SCALE;

// along the longer of its two ways the picture is laid as it is, and only pushed aside along the other: turned, its
// pixels would stand askew on the screen's
function leanTo(context, { dx, dy, isDown }) {
  if (isDown) {
    context.transform(1, 0, dx / dy, 1, 0, 0);
    context.scale(PIXEL, Math.sign(dy) * PIXEL);
  } else {
    context.transform(1, dy / dx, 0, 1, 0, 0);
    context.scale(Math.sign(dx) * PIXEL, PIXEL);
  }
}

// where in the strip each piece begins: it runs on by `flow` of its pixels, and begins anew at its end
function piecesOf(long, { strip, flow }) {
  const pieces = [];
  for (let at = 0; at < long;) {
    const start = (((at - flow) % strip) + strip) % strip;
    const size = Math.min(strip - start, long - at);
    pieces.push({ at, start, size });
    at += size;
  }

  return pieces;
}

// a strip of light laid end to end from one point to another, whatever way that is, and running that way; `down` is the
// sheet for a steep one
export function drawRun({ context }, sheets, { from, to, name, down = name, frame, flow = 0 }) {
  const dx = to.x - from.x;
  const dy = to.y - from.y;
  const isDown = Math.abs(dy) > Math.abs(dx);
  const sheet = isDown ? down : name;
  const long = Math.round(Math.max(Math.abs(dx), Math.abs(dy)) * RENDER_SCALE);
  if (!sheets.ready[sheet] || long === 0) {
    return;
  }

  const image = sheets.images[sheet];
  const { frameWidth: wide, frameHeight: tall, anchorX, anchorY } = FX_SPRITES[sheet];
  context.save();
  context.translate(snap(from.x), snap(from.y));
  leanTo(context, { dx, dy, isDown });
  for (const { at, start, size } of piecesOf(long, { strip: isDown ? tall : wide, flow })) {
    if (isDown) {
      context.drawImage(image, frame * wide, start, wide, size, -anchorX, at, wide, size);
    } else {
      context.drawImage(image, frame * wide + start, 0, size, tall, at, -anchorY, size, tall);
    }
  }

  context.restore();
}
