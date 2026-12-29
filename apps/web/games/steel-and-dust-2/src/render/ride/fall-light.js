import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { trait } from '../scene/ambient/motion.js';

// the grit that comes down between the planks, and how long a grain of it shows
const GRAINS = 26;
const GRAIN_LIFE = 24;

// the rows between which he is through the ring, and it dies behind him
const PASSED = [16, 104];
// and those in which what it throws up the walls goes: it lies over the open cave's first rows too, so
// it never ends on them
const DARKENS = [104, VIEW_HEIGHT];

// how far a value has come from one end to the other, whichever of them is the larger
const shareOf = ([from, to], value) => Math.min(1, Math.max(0, (value - from) / (to - from)));

// the lantern's light falls through between the planks before they go, stronger the longer they groan,
// and grit with it
export function drawSlits(painter, piece, { ride, floor, middle, colors }) {
  const share = ride.time / Math.max(1, ride.brace);
  if (!piece?.ready || share >= 1) {
    return;
  }

  const { context } = painter;
  const { image } = piece;
  context.globalAlpha =
    Math.min(1, share * 1.5) * (Math.sin(ride.time * 1.7) < share - 0.7 ? 0.5 : 0.9);
  context.drawImage(image, Math.round(middle - image.width / 2), floor + 3);

  painter.use(colors.dust);
  for (let i = 0; i < Math.round(GRAINS * share); i++) {
    const age = (ride.time + trait(i, 1) * GRAIN_LIFE) % GRAIN_LIFE;
    const x = Math.round(middle + (trait(i, 2) - 0.5) * image.width * 0.9);
    const size = 1 + Math.floor(trait(i, 3) * 2);
    painter
      .alpha(1 - age / GRAIN_LIFE)
      .rect(x, Math.round(floor + 4 + age * age * 0.07), size, size);
  }

  painter.alpha(1);
}

// the one ring of cold light at the bottom: a spark at first, then as wide as the way down, and it is
// gone as he comes out through it
export function drawRing(context, { ring, glow, sprites, fall }) {
  const [disc, cold] = [sprites[ring.name], sprites[glow.name]];
  const nears = shareOf(PASSED, fall.end);
  if (!disc?.ready || !cold?.ready || fall.elapsed < ring.ticks[0] || nears <= 0) {
    return;
  }

  const { image } = disc;
  const tall = image.height / ring.steps;
  const step = Math.min(
    ring.steps - 1,
    Math.floor(shareOf(ring.ticks, fall.elapsed) ** 1.6 * ring.steps),
  );
  const left = Math.round(fall.middle - image.width / 2);
  const top = Math.round(Math.min(ring.row, fall.end) - tall / 2);

  context.globalAlpha = shareOf(glow.ticks, fall.elapsed) * glow.most * shareOf(DARKENS, fall.end);
  context.drawImage(cold.image, 0, VIEW_HEIGHT - cold.image.height);
  context.globalAlpha = nears;
  context.drawImage(image, 0, step * tall, image.width, tall, left, top, image.width, tall);
  context.globalAlpha = 1;
}

// the light that breaks over him as he drops out of the dark into the open cave, and dies away
export function drawBreakout(painter, { flash, end, colors }) {
  const share = Math.min(
    shareOf([VIEW_HEIGHT, flash.peak], end),
    shareOf([flash.gone, flash.peak], end),
  );
  if (share <= 0) {
    return;
  }

  const { context } = painter;
  context.globalCompositeOperation = 'lighter';
  painter
    .alpha(flash.most * share)
    .use(colors.coldlight)
    .rect(0, 0, VIEW_WIDTH, VIEW_HEIGHT);
  painter.alpha(1);
  context.globalCompositeOperation = 'source-over';
}
