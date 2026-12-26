import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';

export function clipBelow(context, below) {
  context.beginPath();
  context.rect(0, below, VIEW_WIDTH, Math.max(0, VIEW_HEIGHT - below));
  context.clip();
}

// a layer with `ticks` ([from, to], ticks of the ride) is shown only between them, for what
// happens while the ride still stands
export function isInTicks(layer, { time = 0 }) {
  const [from, to] = layer.ticks ?? [0, Infinity];

  return time >= from && time < to;
}

// such a layer plays from its own first tick, not by the clock on the wall
export const layerTick = ({ ticks }, { tick = 0, time = 0 }) => (ticks ? time - ticks[0] : tick);

// a layer with a `ceiling` stays under what comes down behind the shaft: none of it shows above the
// row `ceiling` rows into the shaft from the zone it leads to
const headRow = ({ scroll, shaftHeight, direction }) =>
  direction > 0 ? scroll - shaftHeight : VIEW_HEIGHT - scroll;

export const ceilingRow = (layer, layout) => headRow(layout) + layer.ceiling;

// one with a `sill` as well ends that many rows into the shaft, where another goes on from it
export function clipToWindow(context, layer, layout) {
  const top = ceilingRow(layer, layout);
  const bottom = layer.sill === undefined ? VIEW_HEIGHT : headRow(layout) + layer.sill;
  context.beginPath();
  context.rect(0, top, VIEW_WIDTH, Math.max(0, bottom - top));
  context.clip();
}
