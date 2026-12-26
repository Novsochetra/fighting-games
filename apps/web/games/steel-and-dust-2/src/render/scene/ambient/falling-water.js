import { VIEW_HEIGHT } from '../../../config.js';
import { drawFx } from './fx-sprite.js';
import { playingFrame } from './playing-frame.js';
import { waterRowAt } from './water-row.js';

const SPEED = 2;

// falling water stops at its floor (`to`), or higher up at the water that has risen over it; one on
// a far layer, or down the outside of a pool's wall (`outside`), never meets the road's own water
export function fallFoot(loop, { game, zoneLeft = 0 }) {
  const floor = loop.fall.to ?? VIEW_HEIGHT;
  const isApart = (loop.parallax ?? 1) !== 1 || loop.fall.outside;
  const water = isApart ? null : waterRowAt(game, zoneLeft + loop.x);

  return water === null ? floor : Math.min(floor, water);
}

export function fallSlices({ top, foot, height, run }) {
  const slices = [];
  for (let y = top - height + (run % height); y < foot; y += height) {
    const from = Math.max(top, y);
    const to = Math.min(foot, y + height);
    if (to > from) {
      slices.push({ y: from, sourceY: from - y, rows: to - from });
    }
  }

  return slices;
}

function drawStream(painter, { loop, piece, box, foot }, tick) {
  const { context } = painter;
  const run = Math.floor((tick + (loop.phase ?? 0)) * (loop.fall.speed ?? SPEED));
  const scale = piece.image.height / box.height;

  context.save();
  context.imageSmoothingEnabled = false;
  context.globalAlpha = loop.alpha ?? 1;
  context.globalCompositeOperation = loop.blend ?? 'source-over';
  for (const { y, sourceY, rows } of fallSlices({ top: box.y, foot, height: box.height, run })) {
    const source = [0, sourceY * scale, piece.image.width, rows * scale];
    context.drawImage(piece.image, ...source, box.x, y, box.width, rows);
  }

  context.restore();
}

function drawEnd(painter, { end, x, row }, { sprites, tick }) {
  const name = playingFrame(end, tick);
  const image = sprites?.[name]?.image;
  if (image) {
    const y = row - image.height + (end.sink ?? 0);
    const look = { alpha: end.alpha, blend: end.blend ?? 'source-over' };
    drawFx(painter, sprites, name, { x: x - (image.width >> 1), y, ...look });
  }
}

// water falling from `y`: its picture runs down for ever, the `lip` it spills over at its top and
// its `foam` on the row it falls to, wherever the flood has brought that; each end stands on its
// row, `sink` rows into it
export function drawFall(painter, { loop, piece, box }, air) {
  const foot = fallFoot(loop, air);
  if (foot <= box.y) {
    return;
  }

  drawStream(painter, { loop, piece, box, foot }, air.tick);

  const { lip, foam } = loop.fall;
  const x = box.x + (box.width >> 1);
  if (lip) {
    drawEnd(painter, { end: lip, x, row: box.y }, air);
  }

  if (foam) {
    drawEnd(painter, { end: foam, x, row: foot }, air);
  }
}
