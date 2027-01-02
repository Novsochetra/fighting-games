import { FX_SPRITES } from '../../data/fx-sprites.js';
import { onScreenPixels } from './fx-sheets.js';

const NAME = 'siegeMark';
const CLAW = 9;
const UNDER = 1;
// its last two pictures flicker while the blow is on its way down
const BUILDS = 6;
const SOON = 0.84;
// a pit as long as this is the way he will run: it only glows, or half the court would be in flames
const LONG = 60;
const GLOWS = 4;
const PIXELS = 2;

export function pitFrame({ half, share, tick, isLoose }) {
  if (isLoose) {
    return share < SOON / 4 ? 0 : 1;
  }

  const frame = share < SOON ? Math.floor((share / SOON) * BUILDS) : BUILDS + ((tick >> 2) % 2);

  return half > LONG ? Math.min(frame, GLOWS) : frame;
}

// the broken floor between the two claws, every other piece of it turned round so that each runs on into the next
function piecesOf(wide, middle) {
  const count = Math.ceil(wide / middle);

  return Array.from({ length: count }, (_, i) => {
    const width = Math.min(middle, wide - i * middle);
    const isTurned = i % 2 === 1;

    return { at: i * middle, width, isTurned, from: isTurned ? middle - width : 0 };
  });
}

function drawPiece(context, image, { left, top, width, from, height, frameAt, isTurned }) {
  context.save();
  context.translate(isTurned ? left + width : left, top);
  context.scale(isTurned ? -1 : 1, 1);
  context.drawImage(image, frameAt + from, 0, width, height, 0, 0, width, height);
  context.restore();
}

// where a blow will fall: the floor breaks open between two stone claws and the fire under it comes up. While he still
// looks for his place (`isLoose`) there are only the cracks, which go with the hero; the claws stand where it is settled
export function drawFirePit({ context }, sheets, mark) {
  if (!sheets.ready[NAME]) {
    return;
  }

  const { frameWidth, frameHeight: height } = FX_SPRITES[NAME];
  const wide = Math.round(mark.half * 2);
  const left = onScreenPixels(mark.x - wide / 2, PIXELS);
  const image = sheets.images[NAME];
  const cell = {
    top: onScreenPixels(mark.floor + UNDER - height, PIXELS),
    ...{ height, frameAt: pitFrame(mark) * frameWidth },
  };

  context.globalAlpha = 1;
  for (const { at, width, isTurned, from } of piecesOf(wide - CLAW * 2, frameWidth - CLAW * 2)) {
    const piece = { ...cell, left: left + CLAW + at, width, isTurned, from: CLAW + from };
    drawPiece(context, image, piece);
  }

  if (!mark.isLoose) {
    drawPiece(context, image, { ...cell, left, width: CLAW, from: 0 });
    const right = { left: left + wide - CLAW, width: CLAW, from: frameWidth - CLAW };
    drawPiece(context, image, { ...cell, ...right });
  }
}
