import { colsFrom } from './24-beng-mealea-grid.js';

const roofs = colsFrom(0);
const passages = colsFrom(4);
const sanctuary = colsFrom(8);

// the ridge gives way over the dark he has already looked down into: level ground under it on the roof,
// and on the heap from the passages' first column on
export const ROOFS_EXIT = {
  kind: 'fall',
  at: roofs(63),
  width: 80,
  arriveAt: passages(0),
  ride: 150,
  brace: 40,
  ease: [14, 22],
  midFloor: 112,
  driftOver: [0.24, 0.76],
  standAboard: true,
  art: 'bmFall',
};

// the raiders' block hoist, up through the heap to the rim of the court; one last pair cuts in from a
// side tunnel, and after them nobody
export const PASSAGES_EXIT = {
  kind: 'lift',
  at: passages(63),
  width: 96,
  arriveAt: sanctuary(0),
  ride: 540,
  brace: 30,
  ease: [50, 70],
  midFloor: 152,
  board: 12,
  driftOver: [0.2, 0.8],
  standAboard: true,
  // shut again under it once it has set them down
  opening: 'ride',
  art: 'bmHoist',
  fights: [{ at: 0.4, kinds: ['knife', 'shield'], from: 'ledge', first: 'right' }],
};
