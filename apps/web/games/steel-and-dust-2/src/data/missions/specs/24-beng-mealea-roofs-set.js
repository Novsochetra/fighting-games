import { colsFrom } from './24-beng-mealea-grid.js';

const col = colsFrom(0);
const ROAD_ROW = 184;

// a picture laid by the rows of the screen: its middle, the row its last one ends on, and the rise of
// the ground under that middle, which it is measured from
const liftOf = (foot, rise) => ROAD_ROW - rise - foot;
const laidAt = (name, middle, foot, rise) => [middle, name, liftOf(foot, rise)];
const behindAt = (name, middle, foot, rise) => [middle, name, 'behind', liftOf(foot, rise)];

// what is seen in the open galleries under the roofs, the cold floor of the ones he walks through, the
// fig that stands astride it all, and its boughs, which hang over the top of the screen
export const ROOFS_SET = [
  behindAt('roofs-arcade', 88, 202, 64),
  behindAt('roofs-gallery', col(27), 216, 0),
  behindAt('roofs-hall', 788, 206, -8),
  behindAt('roofs-last-gallery', 1044, 206, 40),
  // the window low in the first wall, half its balusters gone
  behindAt('roofs-balusters', col(-6.5), 200, 48),
  laidAt('roofs-gallery-floor', col(27), 216, 0),
  laidAt('roofs-camp-floor', 776, 216, -8),
  laidAt('roofs-climb', 902, 216, 40),
  // rubble lies in the shade over a floor nobody can reach, and rain stands on the last one: only the ways
  // he can go have a lit lip
  laidAt('roofs-rubble-arcade', 88, 216, 64),
  laidAt('roofs-last-edge', 1041, 216, 40),
  // the eave over the lamp in the second bay, and the ridge's end, both in the light they have there
  laidAt('roofs-lit-eave', 582, 163, -16),
  laidAt('roofs-cap-east', 1128, 170, 56),
  laidAt('roofs-fig', col(24.5), 190, -16),
  // what breaks the long walls: a root out of a cracked joint, a fig that has just found one, a pier
  laidAt('roofs-joint-wall', -175, 216, 48),
  laidAt('roofs-first-wall', -24, 216, 64),
  laidAt('roofs-second-wall', 176, 216, 64),
  laidAt('roofs-over-ledge', -30, 198, 64),
  laidAt('roofs-squeezed', 176, 214, 64),
  laidAt('roofs-pier', 929, 214, 64),
  // where a roof ends in the air it is closed with stones, and roots have found them
  laidAt('roofs-end', 874, 151, -16),
  laidAt('roofs-end-west', 295, 143, 8),
  laidAt('roofs-end-torn', 918, 146, 64),
  laidAt('roofs-heel', 713, 145, -8),
  [col(19), 'roofs-bough-0', 'sky', 5],
  [col(28.4), 'roofs-bough-2', 'sky', 5],
  [col(24), 'roofs-bough-1', 'sky', 9],
];
