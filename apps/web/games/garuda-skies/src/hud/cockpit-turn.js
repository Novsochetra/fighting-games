import { HEAD_TILTS } from '../cameras/poses.js';
import { tiltOf, turnOf } from '../cameras/look-round.js';
import { clamp } from '../lib/scalar.js';

const STEEPEST = 1.45;

const slope = (angle) => Math.tan(clamp(angle, -STEEPEST, STEEPEST));

// The panel belongs to the jet: as the pilot's head turns one way it slides off the other.
export function slideOf(look, { lens, pixels }) {
  const [wide, tall] = lens;

  return {
    x: Math.round((-slope(turnOf(look)) / wide) * (pixels.width / 2)),
    y: Math.round((slope(tiltOf(look, HEAD_TILTS)) / tall) * (pixels.height / 2)),
  };
}

const slidScreen = (box, { x, y }) => ({ ...box, x: box.x + x, y: box.y + y });

export const slidLayout = (layout, slide) => ({
  ...layout,
  middle: layout.middle + slide.x,
  top: layout.top + slide.y,
  left: slidScreen(layout.left, slide),
  center: slidScreen(layout.center, slide),
  right: slidScreen(layout.right, slide),
  glass: {
    ...layout.glass,
    top: layout.glass.top + slide.y,
    bottom: layout.glass.bottom + slide.y,
  },
});
