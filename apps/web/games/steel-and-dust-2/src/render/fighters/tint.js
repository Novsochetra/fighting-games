import { layFrame } from './lay-frame.js';
import { paintRecoloured } from './recolour.js';

const MAX_TINTED_FRAMES = 64;

export function createTintCache(createCanvas) {
  return { createCanvas, frames: new Map() };
}

function paintTint(canvas, frame) {
  const { width, height, color } = frame;
  const context = canvas.getContext('2d');
  context.globalCompositeOperation = 'source-over';
  context.clearRect(0, 0, width, height);
  layFrame(context, frame);
  context.globalCompositeOperation = 'source-in';
  context.fillStyle = color;
  context.fillRect(0, 0, width, height);
  context.globalCompositeOperation = 'source-over';
}

function paintPiece(context, piece, { blend, color }) {
  const { x, y, width, height } = piece;
  layFrame(context, piece);
  context.globalCompositeOperation = blend;
  context.fillStyle = color;
  context.fillRect(x, y, width, height);
  context.globalCompositeOperation = 'destination-in';
  layFrame(context, piece);
  context.globalCompositeOperation = 'source-over';
}

// cutting the colour to one piece would take away all of the others but for the clip
function paintClipped(context, piece, paint) {
  context.save();
  context.beginPath();
  context.rect(piece.x, piece.y, piece.width, piece.height);
  context.clip();
  paintPiece(context, piece, paint);
  context.restore();
}

// the frame's own light and shade under a colour, laid on in one of the canvas's own ways
const paintUnder = (blend) => (canvas, frame) => {
  const { image, width, height, color, parts } = frame;
  const context = canvas.getContext('2d');
  context.globalCompositeOperation = 'source-over';
  context.clearRect(0, 0, width, height);
  if (parts) {
    parts.forEach((part) => paintClipped(context, { ...part, image }, { blend, color }));
  } else {
    paintPiece(context, { ...frame, x: 0, y: 0 }, { blend, color });
  }
};

// `relief`: a carved copy, the stone's color over every line of the figure it was cut from. `lit`: a copy in
// brighter light, each tone raised by as much as the light has of its colour and the black lines left black.
// `raised`: every tone lifted by the whole of the light, the black ones too
const WAYS = {
  recolour: paintRecoloured,
  flat: paintTint,
  relief: paintUnder('color'),
  lit: paintUnder('color-dodge'),
  raised: paintUnder('lighter'),
};

const wayOf = (frame) => Object.keys(WAYS).find((way) => frame[way]) ?? 'flat';

// the least recently used copy makes room, and lends its canvas when it is the right size
function makeRoom(cache, { width, height }) {
  if (cache.frames.size < MAX_TINTED_FRAMES) {
    return cache.createCanvas(width, height);
  }

  const [oldest, canvas] = cache.frames.entries().next().value;
  cache.frames.delete(oldest);
  const fits = canvas.width === width && canvas.height === height;

  return fits ? canvas : cache.createCanvas(width, height);
}

// a solid-color copy of one frame, for flashes, glows and afterimages, or a carved or a lit one, or one in the
// inks of a `recolour`. Tinting whole sheets kept a full-size copy of every sheet in every color for the whole
// session: tens of megabytes on a phone
export function tintedFrame(cache, frame) {
  const way = wayOf(frame);
  const kind = frame.recolour?.id ?? way;
  const id = `${frame.key}|${frame.sx}|${frame.sy}|${frame.color}|${kind}`;
  let canvas = cache.frames.get(id);
  if (canvas) {
    cache.frames.delete(id);
  } else {
    canvas = makeRoom(cache, frame);
    WAYS[way](canvas, frame);
  }

  cache.frames.set(id, canvas);

  return canvas;
}

export function frameSource(cache, frame) {
  if (!frame.color && !frame.recolour) {
    return { image: frame.image, sx: frame.sx, sy: frame.sy };
  }

  return { image: tintedFrame(cache, frame), sx: 0, sy: 0 };
}
