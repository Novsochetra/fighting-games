import { GROUND_Y } from '../../../../src/config.js';
import { rideStretches } from '../../../tour/src/timeline/road.js';

// the columns of the road that are walked on, stretch by stretch: a ride carries the heroes over the
// columns between two zones, so what the ground does there is never seen
export function walkedStretches(mission) {
  const ends = rideStretches(mission);
  const starts = [0, ...ends.map(({ to }) => to)];

  return starts.map((from, i) => ({ from, to: ends[i]?.from ?? mission.length }));
}

export const heightAt = ({ heights }, x) =>
  heights ? heights[Math.min(x, heights.length - 1)] : GROUND_Y;

export function spansOf({ from, to }, lookOf) {
  const spans = [];
  for (let x = from; x < to; x++) {
    const look = lookOf(x);
    const last = spans.at(-1);
    if (last && JSON.stringify(last.look) === JSON.stringify(look)) {
      last.to = x + 1;
    } else {
      spans.push({ from: x, to: x + 1, look });
    }
  }

  return spans;
}
