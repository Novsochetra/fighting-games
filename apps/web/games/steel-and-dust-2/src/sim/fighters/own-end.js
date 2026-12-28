import { updateYielding } from '../bosses/yield.js';
import { updateGoingHome } from '../wall/going-home.js';

// one who is not killed has an end of his own: a boss who yields, a soldier who goes back into his wall
export function ownEndOf({ yielding, goingHome }) {
  if (yielding) {
    return updateYielding;
  }

  return goingHome ? updateGoingHome : null;
}
