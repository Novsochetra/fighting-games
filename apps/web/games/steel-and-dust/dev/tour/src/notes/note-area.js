import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';

// a click with no drag marks a spot of this size around it
const SPOT = 24;
const SMALLEST = 6;

const clamp = (value, most) => Math.min(Math.max(value, 0), most);

function edges(first, second, most) {
  if (Math.abs(first - second) >= SMALLEST) {
    return [clamp(Math.min(first, second), most), clamp(Math.max(first, second), most)];
  }

  return [clamp(first - SPOT / 2, most), clamp(first + SPOT / 2, most)];
}

export function areaBetween(from, to) {
  const [left, right] = edges(from.x, to.x, VIEW_WIDTH);
  const [top, bottom] = edges(from.y, to.y, VIEW_HEIGHT);

  return {
    left: Math.round(left),
    top: Math.round(top),
    width: Math.round(right - left),
    height: Math.round(bottom - top),
  };
}
