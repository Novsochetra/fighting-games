import { drawStamped } from '../stamps.js';

const STEPS = 8;
// an ordered 4 x 4 grid: which pixels of a cell take the next step of the light first
const GRID = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];

const gridAt = (x, y) => (GRID[(y % 4) * 4 + (x % 4)] + 0.5) / 16;
// the same share of a cell's pixels in no grid the eye finds (`loose`): over a sky that is woven itself,
// two grids beat against each other
const looseAt = (x, y) => (52.9829189 * ((0.06711056 * x + 0.00583715 * y) % 1)) % 1;

// which step of the light a pixel of a round one has, 0 where it is clear: a wide skirt that thins
// to nothing before its edge, each step dithered into the next so neither rim nor box shows
export function glowStep(x, y, { width, height, power, loose = false }) {
  const far = Math.hypot(
    (x + 0.5 - width / 2) / (width / 2),
    (y + 0.5 - height / 2) / (height / 2),
  );
  const cover = Math.max(0, 1 - far) ** power * STEPS;

  const first = loose ? looseAt(x, y) : gridAt(x, y);

  return Math.floor(cover) + (first < cover % 1 ? 1 : 0);
}

const inkOf = (ramp, step) =>
  ramp[Math.min(ramp.length - 1, Math.floor((step / STEPS) * ramp.length))];

function drawRow(context, { left, top, row, glow }) {
  const { width, ramp } = glow;
  const lit = context.globalAlpha;

  let run = { from: 0, step: glowStep(0, row, glow) };
  for (let x = 1; x <= width; x++) {
    const step = x < width ? glowStep(x, row, glow) : -1;
    if (step !== run.step) {
      if (run.step > 0) {
        context.fillStyle = inkOf(ramp, run.step);
        context.globalAlpha = lit * Math.min(1, run.step / STEPS);
        context.fillRect(left + run.from, top + row, x - run.from, 1);
      }

      run = { from: x, step };
    }
  }

  context.globalAlpha = lit;
}

// a soft round light added onto the picture (a shade laid on it, by `blend`), its middle on (x, y), a
// whole pixel at a time. It is drawn once on a canvas of its own and laid down from there
export function drawGlow(painter, { name, x, y, alpha, blend = 'lighter', ...glow }) {
  const { context } = painter;
  const { width, height } = glow;
  if (alpha <= 0) {
    return;
  }

  context.save();
  context.imageSmoothingEnabled = false;
  context.globalCompositeOperation = blend;
  context.globalAlpha = Math.min(1, alpha);
  drawStamped(painter, {
    key: `glow:${name}`,
    x: Math.round(x - width / 2),
    y: Math.round(y - height / 2),
    width,
    height,

    draw: (target, left, top) => {
      for (let row = 0; row < height; row++) {
        drawRow(target, { left, top, row, glow });
      }
    },
  });
  context.restore();
}
