import { drawGrit, drawPuddle } from './false-naga-tell.js';

// the water of the slap runs out along the stones before the blades are down: a wet place every so far,
// one after another, all of them there with this much of the time gone
const EVERY = 48;
const ALL_WET = 0.72;
const SHAKES = 0.55;

const spotsOf = ({ from, to }) => {
  const count = Math.max(1, Math.round(Math.abs(to - from) / EVERY));
  const step = (to - from) / count;

  return Array.from({ length: count }, (_, i) => from + (i + 0.5) * step);
};

// `progress` runs from 0 to 1, when the blow is there
export function drawWetLane(painter, sheets, { lane, row, progress, tick }) {
  const spots = spotsOf(lane);
  spots.forEach((x, i) => {
    if (progress * spots.length >= i * ALL_WET) {
      drawPuddle(painter, sheets, { x, y: row, facing: i % 2 ? -1 : 1 });
    }

    if (progress > SHAKES) {
      drawGrit(painter, { x, y: row, tick: tick + i * 5 });
    }
  });
}
