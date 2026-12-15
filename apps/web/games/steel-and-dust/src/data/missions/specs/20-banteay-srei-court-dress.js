import { each, inWall, strew } from './20-banteay-srei-dress-kit.js';

// the king's camp keeps to the court's edges, away from the fight, and leaves the plinth clear for
// the door
export const COURT_DRESS = [
  [30, 'basket'],
  [52, 'court-0', 'behind'],
  [170, 'court-3'],
  [226, 'court-1', 'behind'],
  [244, 'basket'],
  [256, 'court-7', 'behind'],
  ...strew(['terrace-5', 'burn-9', 'terrace-6', 'rubble-4', 'terrace-9'], [10, 248], 20),
  ...each('terrace-6', [152, 170], 'top'),
  ...inWall([
    [276, 'band-lotus', 22],
    [330, 'band-rosette', 22],
  ]),
];
