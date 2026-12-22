import { VIEW_WIDTH } from '../../../config.js';
import { drawStrip } from './water-sheet.js';

// the rows under the line that show what stands over it, each of them this many rows of it
const ROWS = 28;
const SQUASH = 2;
const UNDER = 1;
const ROOM = 16;
const DRIFT = -0.09;
// a step of a join is too short to show anything in
const SHORTEST = 24;
// the picture lies in the swell: slices of it swing aside, the lower the oftener, each in its turn.
// All that swing alike are filled as one path, as the graphics chip minds each use of a caught
// picture and not how much of it is used: `most` keeps them to a pixel either way, so to three
const SLICE = 2;
const SLICES = ROWS / SLICE;
const SWING = { most: 1.49, turn: 1.7, pace: 0.055 };
// where the water starts to run down the slices stop short, each by its own px
const TORN = [5, 17, 0, 11, 23, 8, 14, 2, 20, 10, 26, 6, 16, 1];

function glassOf(art) {
  if (!art.glass) {
    const canvas = art.createCanvas(VIEW_WIDTH + ROOM, ROWS);
    art.glass = { canvas, context: canvas.getContext('2d') };
    art.glass.context.imageSmoothingEnabled = false;
  }

  return art.glass;
}

// the part of the run on the canvas now, whatever the camera's shake, punch or ride did to it
function placeOn(context, run) {
  const { a: scale, e: x, f: y } = context.getTransform();
  const from = Math.ceil(Math.max(run.from, -x / scale));
  const to = Math.floor(
    Math.min(run.to, (context.canvas.width - x) / scale, from + VIEW_WIDTH + ROOM),
  );

  return { from, to, width: to - from, scale, x, y };
}

// a reflection caught this few ticks ago with the camera this near is still true enough, and
// catching one costs the frame a copy of itself
const KEPT_TICKS = 2;
const KEPT_WAY = 6;

function isKept(kept, { run, tick, cameraX }) {
  const age = tick - kept?.tick;

  return (
    kept?.run.flood === run.flood &&
    age >= 0 &&
    age < KEPT_TICKS &&
    Math.abs(kept.cameraX - cameraX) <= KEPT_WAY
  );
}

const swingOf = (slice, tick) =>
  Math.round(SWING.most * (slice / SLICES) * Math.sin(slice * SWING.turn + tick * SWING.pace));

const isSwung = (swing, tick) => (slice) => swingOf(slice, tick) === swing;

const EVERY_SLICE = Array.from({ length: SLICES }, (_, slice) => slice);

function turnOver(context, { art, run, tick }) {
  const { from, to, width, scale, x, y } = placeOn(context, run);
  if (!(width >= SHORTEST)) {
    return null;
  }

  const { canvas, context: glass } = glassOf(art);
  const tall = ROWS * SQUASH;
  const source = [from * scale + x, (run.row - tall) * scale + y, width * scale, tall * scale];
  glass.globalCompositeOperation = 'copy';
  glass.setTransform(1, 0, 0, -1, 0, ROWS);
  glass.drawImage(context.canvas, ...source, 0, 0, width, ROWS);
  glass.setTransform(1, 0, 0, 1, -from, 0);
  glass.globalCompositeOperation = 'destination-out';
  drawStrip(glass, art.mirror.image, { from, to, y: 0, shift: Math.floor(tick * DRIFT) });

  const torn = { left: from === run.from && x + from * scale > 0, right: to === run.to };

  return {
    picture: context.createPattern(canvas, 'no-repeat'),
    from,
    width,
    y: run.row + UNDER,
    torn,
  };
}

// what the frame shows just over the line, turned over and torn into level strokes: caught before
// the sheet is laid over the feet of what stands there, and laid on the sheet after it
export function catchMirror(context, runs, { art, tick, cameraX }) {
  const run = runs.find(({ from, to }) => to - from >= SHORTEST);
  if (!run || !art.mirror.ready || !context.getTransform) {
    return null;
  }

  if (!isKept(art.kept, { run, tick, cameraX })) {
    art.kept = { run, tick, cameraX, mirror: turnOver(context, { art, run, tick }) };
  }

  return art.kept.mirror;
}

const cutsOf = ({ left, right }, slice) => [
  left ? TORN[slice] : 0,
  right ? TORN[(slice + 5) % TORN.length] : 0,
];

function traceSlices(context, slices, { width, torn }) {
  context.beginPath();
  for (const slice of slices) {
    const [left, right] = cutsOf(torn, slice);
    context.rect(left, slice * SLICE, Math.max(0, width - left - right), SLICE);
  }
}

export function layMirror(context, mirror, { main, tick }) {
  if (!mirror || !main) {
    return;
  }

  const { picture, from, y } = mirror;
  context.globalAlpha = main.mirror;
  context.fillStyle = picture;
  for (const swing of [-1, 0, 1]) {
    const slices = EVERY_SLICE.filter(isSwung(swing, tick));
    if (slices.length) {
      context.translate(from + swing, y);
      traceSlices(context, slices, mirror);
      context.fill();
      context.translate(-from - swing, -y);
    }
  }

  context.globalAlpha = 1;
}
