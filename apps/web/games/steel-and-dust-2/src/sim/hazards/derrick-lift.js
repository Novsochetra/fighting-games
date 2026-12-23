import { DERRICK } from '../../data/derricks.js';
import { smoothstep } from '../../lib/math.js';

// a block with a `raise` waits wound up that much higher, over everybody's heads: `lift` is the share of
// it that it hangs at now
export const firstLift = ({ raise }) => (raise ? 1 : 0);

export const raisedBy = ({ raise = 0, lift }) => raise * lift;

// let down to its swing in the ticks its rope is made ready
export function letDown(derrick) {
  if (derrick.raise) {
    derrick.lift = 1 - smoothstep(derrick.time / DERRICK.loosed);
  }
}

export function windUp(derrick) {
  if (derrick.raise) {
    derrick.lift = Math.min(1, derrick.lift + 1 / derrick.beat);
  }
}
