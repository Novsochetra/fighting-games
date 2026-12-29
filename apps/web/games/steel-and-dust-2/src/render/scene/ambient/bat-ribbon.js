import { VIEW_WIDTH } from '../../../config.js';
import { wrapX } from './motion.js';

const BEATS = 4;
const BEAT_TICKS = 5;

// the row a ribbon's middle runs on over a column of the picture: a slope and a few long waves, each
// [height, length, ticks to go by] moving on its own slow time, so it winds and never lies the same
export function ribbonRow({ y, slope = 0, waves }, x, tick) {
  const waved = waves.reduce(
    (sum, [height, length, ticks], i) => {
      const turn = (x / length + tick / ticks) * Math.PI * 2;

      return sum + Math.sin(turn + i * 2.2) * height;
    },
    y + slope * x,
  );

  return Math.round(waved);
}

const sizeAt = (sizes, x) => sizes.reduce((size, [from, next]) => (x >= from ? next : size), 0);

// the columns of the picture the ribbon crosses, put together while they lie on one row and show one
// size: [{ x, width, row, size }]
export function ribbonRuns(ribbon, { cameraX, tick }) {
  const { span = [0, VIEW_WIDTH], sizes, parallax = 0 } = ribbon;
  const shift = Math.round(cameraX * parallax);
  const runs = [];
  for (let x = Math.max(0, span[0] - shift); x < Math.min(VIEW_WIDTH, span[1] - shift); x++) {
    const row = ribbonRow(ribbon, x + shift, tick);
    const size = sizeAt(sizes, x + shift);
    const last = runs[runs.length - 1];
    if (last && last.row === row && last.size === size) {
      last.width++;
    } else {
      runs.push({ x, width: 1, row, size });
    }
  }

  return runs;
}

// a run of columns may meet the end of the strip, which goes on from its start again
function drawRun(context, image, { run, from, top, height }) {
  const first = Math.min(run.width, image.width - from);
  const y = run.row - (height >> 1);
  context.drawImage(image, from, top, first, height, run.x, y, first, height);
  if (first < run.width) {
    const rest = run.width - first;
    context.drawImage(image, 0, top, rest, height, run.x + first, y, rest, height);
  }
}

// the ribbon of bats that pours over the plain at evening, a strip of them laid along a winding line,
// smaller and paler the farther it has flown (`sizes`: [from column, size]), all flying to the left
export function drawBatRibbon(painter, { effect: ribbon, tick, cameraX = 0, sprites, share = 1 }) {
  const piece = sprites?.[ribbon.sheet];
  if (!piece?.ready) {
    return;
  }

  const { context } = painter;
  const { image } = piece;
  const height = image.height / (BEATS * 4);
  const beat = Math.floor(tick / BEAT_TICKS) % BEATS;
  const flown = tick * (ribbon.speed ?? 0.5);
  const shift = Math.round(cameraX * (ribbon.parallax ?? 0));

  context.save();
  context.globalAlpha = (ribbon.alpha ?? 1) * share;
  for (const run of ribbonRuns(ribbon, { cameraX, tick })) {
    const from = Math.floor(wrapX(run.x + shift + flown, image.width));
    drawRun(context, image, { run, from, top: (run.size * BEATS + beat) * height, height });
  }

  context.restore();
}
