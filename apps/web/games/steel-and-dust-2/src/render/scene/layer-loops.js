import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';

// how far a layer has gone by with the scenery of a gallop (sim/gallop/), which runs on past a raft
// that holds its place; only a layer with a `loop` does
export const passedBy = (layer, game) =>
  layer.loop ? (game?.gallop?.run.rush ?? 0) * layer.parallax : 0;

// where a layer's picture lies once so much of it has gone by: its first part, then the columns of
// its `loop` [from, to] over and over, each with the part of the screen it shows in
export function loopedRuns({ loop }, x, passed) {
  const [from, to] = loop;
  const long = to - from;
  const start = x - passed;
  const runs = [{ x: start, left: start, right: start + to }];
  const first = Math.max(0, Math.floor((-start - to) / long));
  for (let i = first; start + to + i * long < VIEW_WIDTH; i++) {
    const left = start + to + i * long;
    runs.push({ x: left - from, left, right: left + long });
  }

  return runs
    .filter(({ left, right }) => right > 0 && left < VIEW_WIDTH)
    .map((run) => ({
      x: Math.round(run.x),
      left: Math.round(run.left),
      right: Math.round(run.right),
    }));
}

export function drawRuns(context, { layer, x, passed }, drawAt) {
  if (!passed) {
    drawAt(x);
    return;
  }

  for (const run of loopedRuns(layer, x, passed)) {
    context.save();
    context.beginPath();
    context.rect(run.left, 0, run.right - run.left, VIEW_HEIGHT);
    context.clip();
    drawAt(run.x);
    context.restore();
  }
}
