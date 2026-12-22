import { tileHash } from './tile-cells.js';

// a thing that hangs in the air on its wings (`hover`: how far it drifts each way, and how slowly)
// wanders about its spot in a slow loop of its own, never quite the same twice
export function hoverOf({ art, left, top }, tick) {
  if (!art.hover) {
    return [0, 0];
  }

  const { reach, period } = art.hover;
  const beat = (tick + (tileHash(left, top) % period)) / period;
  const x = (Math.sin(beat * Math.PI * 2) + 0.4 * Math.sin(beat * Math.PI * 5.3)) / 1.4;
  const y = Math.sin(beat * Math.PI * 3.1 + 1.3);

  return [Math.round(reach[0] * x), Math.round(reach[1] * y)];
}
