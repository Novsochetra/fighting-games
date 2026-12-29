import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { trait } from '../scene/ambient/motion.js';

const STREAKS = 13;
const WIND_PACE = 9;

// where the weight hangs that balances a hoist: it comes down as fast as the deck goes up, so past
// the heroes at twice the pace of the wall, and level with them at `at`, a share of the ride
export const weightTop = ({ at, level }, { progress, travel }) =>
  Math.round(level + (progress - at) * travel * 2);

function drawRope(context, { rope, x, foot }) {
  const left = Math.round(x - rope.width / 2);
  for (let top = foot - rope.height; top > -rope.height; top -= rope.height) {
    context.drawImage(rope, left, top);
  }
}

// its rope runs down past the heroes from then on, to wherever it is by now under them
export function drawPassingWeight(painter, { scene, show, layout, middle, colors }) {
  const { weight } = show;
  const sprites = scene.backdrop.zoneScenes?.fx ?? {};
  const [stones, rope] = [sprites[weight.name], sprites[weight.rope]];
  if (!stones?.ready || !rope?.ready) {
    return;
  }

  const { image } = stones;
  const x = middle + weight.x;
  const top = weightTop(weight, layout);
  if (top < -image.height) {
    return;
  }

  const { context } = painter;
  const roof = Math.max(0, layout.scroll - layout.travel + weight.wheel);
  context.save();
  context.beginPath();
  context.rect(0, roof, VIEW_WIDTH, VIEW_HEIGHT);
  context.clip();
  drawRope(context, {
    rope: rope.image,
    x,
    foot: Math.min(top + 2, VIEW_HEIGHT + rope.image.height),
  });
  context.restore();

  context.drawImage(image, Math.round(x - image.width / 2), top);
  drawBreath(painter, { top, x, colors });
}

// the air it pushes before it goes by in a few pale strokes
function drawBreath(painter, { top, x, colors }) {
  if (top > VIEW_HEIGHT) {
    return;
  }

  painter.use(colors.mote);
  for (let i = 0; i < STREAKS; i++) {
    const long = 6 + Math.floor(trait(i, 1) * 16);
    const y = top - 46 + trait(i, 2) * 150;
    painter
      .alpha(0.12 + trait(i, 3) * 0.2)
      .rect(Math.round(x - 40 + trait(i, 4) * 80), Math.round(y), 1, long);
  }

  painter.alpha(1);
}

// and the wind of the bats, going up with them
export function drawWind(painter, { elapsed, until, colors }) {
  if (elapsed < 0 || elapsed > until) {
    return;
  }

  const span = VIEW_HEIGHT + 60;
  painter.use(colors.mote);
  for (let i = 0; i < STREAKS; i++) {
    const long = 10 + Math.floor(trait(i, 1) * 22);
    const y =
      span - ((elapsed * WIND_PACE * (0.7 + trait(i, 2) * 0.6) + trait(i, 3) * span) % span);
    painter
      .alpha(0.1 + trait(i, 4) * 0.14)
      .rect(Math.round(trait(i, 5) * VIEW_WIDTH), Math.round(y - 40), 1, long);
  }

  painter.alpha(1);
}
