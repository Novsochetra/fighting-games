import { clamp } from '../../lib/math.js';

const OFF_HIS_FEET = new Set(['juggle', 'down']);

// what one knocked off his feet let go of comes down where he will take it up, swinging out ahead of him
// on the way (`swings`) or it would cross his body. `within` is the part of a short deck it lies on whole
// (sim/gallop/gear.js)
export function keepBeside(gear, { lies, swings = 0 }) {
  const { by } = gear;
  if (by.removed || !OFF_HIS_FEET.has(by.state)) {
    Object.assign(gear, { by: null, duration: 0 });
    return;
  }

  gear.flown++;
  gear.time = 0;
  const share = Math.min(1, gear.flown / gear.flies);
  const out = swings * Math.min(1, share * 4, (1 - share) * 5);
  const x = by.x + by.facing * (gear.off + (lies - gear.off) * share + out);
  gear.x = gear.within ? clamp(x, ...gear.within) : x;
}
