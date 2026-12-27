import { trait } from '../scene/ambient/motion.js';

const THREADS = 4;
// each goes up this far, a little more or less, before it comes again
const WAY = { least: 210, more: 120 };
const FASTEST = 7;
const GRAINS = { least: 3, more: 4 };
// how far one grain lags behind the last, and how far aside it has blown
const LAG = { least: 3, more: 15 };
const ASIDE = 5;

// where each one goes up: beside them on both sides, never over them, and none near the next
const placeOf = (i, { left, right }) =>
  i % 2
    ? left - 12 - Math.round(trait(i, 1) * 24) - i * 22
    : right + 10 + Math.round(trait(i, 1) * 24) + i * 34;

function drawThread(painter, { i, x, y, colors }) {
  const count = GRAINS.least + Math.floor(trait(i, 2) * GRAINS.more);
  const [grain, shade] = [colors.grain ?? colors.dust, colors.grainShade ?? colors.dustShade];
  let lag = 0;
  for (let j = 0; j < count; j++) {
    const seed = i * 17 + j;
    const thick = j === 0 || trait(seed, 3) > 0.75;
    painter.use(trait(seed, 4) > 0.45 ? grain : shade);
    painter.rect(x + Math.round(trait(seed, 5) * ASIDE), y - lag, thick ? 2 : 1, j % 2 ? 1 : 2);
    lag += LAG.least + Math.round(trait(seed, 6) * LAG.more);
  }
}

export function drawFallGrains(painter, { left, right, feet, time, colors }) {
  painter.alpha(1);
  for (let i = 0; i < THREADS; i++) {
    const way = WAY.least + Math.round(trait(i, 7) * WAY.more);
    const climbed = time * (FASTEST - (i % 3)) + Math.round(trait(i, 8) * way);
    const y = feet + 90 - (climbed % way);
    drawThread(painter, { i, x: placeOf(i, { left, right }), y, colors });
  }
}
