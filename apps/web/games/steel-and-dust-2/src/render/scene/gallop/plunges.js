import { VIEW_HEIGHT } from '../../../config.js';
import { PLUNGE } from '../../../data/gallop-plunges.js';
import { drawLakeFrame } from '../lake-sprites.js';

const REACH = 60;

function drawPart(context, sheets, { x, y, time }, part) {
  const { name, from, along, facing, every, frames } = part;
  const frame = Math.floor((time - from) / every);
  if (frame >= 0 && frame < frames) {
    drawLakeFrame(context, sheets, { name, frame, x: x + along, y, facing });
  }
}

// between the far water and the hulls: the raft is never seen through a splash, as if the lake broke
// through its planks
export function drawPlunges({ context }, { gallop, sheets }) {
  for (const plunge of gallop.plunges) {
    [...PLUNGE.rings, ...PLUNGE.parts].forEach((part) => {
      drawPart(context, sheets, plunge, part);
    });
  }
}

// how far off the ends of the raft it is, less than nothing where the two lie over one another
const offTheHull = (raft, { x }) => Math.max(raft.x - x, x - raft.x - raft.width);

export function drawPlungeFoam({ context }, { gallop, raft, sheets }, isNear) {
  const top = raft.y + PLUNGE.low;
  const free = gallop.plunges.filter(
    (plunge) => isNear(plunge.y) && offTheHull(raft, plunge) > PLUNGE.clear,
  );
  for (const plunge of free) {
    context.save();
    context.beginPath();
    context.rect(plunge.x - REACH, top, REACH * 2, VIEW_HEIGHT - top);
    context.clip();
    PLUNGE.parts.forEach((part) => drawPart(context, sheets, plunge, part));
    context.restore();
  }
}
