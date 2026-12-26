import { playing, still } from './neak-pean-dress-make.js';

// what the raft goes by, in the morning's air so whoever fights before it is read first
// (gallop-fields.js), and the dark plants that whip past before it (gallop-fronts.js)
const PASSING = `pale-dead-tree-nest pale-dead-fork pale-old-blocks`;

// and the pieces painted as fine as the raft (np_gallop_perches.py, _canoe.py, _lotus.py, _plants.py, _passing.py)
const FINE = { density: 2 };
const PASSING_FINE = `pale-fishing-sweep pale-boy-stump pale-stage pale-lily-bud pale-lily-torn pale-lily-drift pale-lotus-open pale-lotus-old
  pale-lotus-low pale-canoe pale-canoe-empty pale-broken-walk pale-cattails pale-branch
  front-cattails front-branch front-post`;

export const NEAK_PEAN_GALLOP_DRESS = {
  ...still(PASSING),
  ...still(PASSING_FINE, FINE),
  // the kerb it stands on is walked, and its roots hang down from there into the lake
  ...still('gl-gate-tree', { sink: 21 }),
  ...still('gl-first-tree'),
  ...playing('gl-gate-day', 4, 46),
  ...still('gl-bank', { sink: 30 }),
  ...still('gl-walk', { anchor: 'left' }),
  ...playing('pale-lotus-a pale-lotus-b', 6, 16, FINE),
  ...playing('frog', 2, 45),
  ...playing('frog-leap', 2, 40),
  ...playing('hen', 5, 14),
};
