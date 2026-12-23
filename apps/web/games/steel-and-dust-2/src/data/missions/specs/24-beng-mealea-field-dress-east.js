import { behindAt, kit } from './24-beng-mealea-field-kit.js';

// how far down under the terrace its hollows' floors are
const CROFT = -48;

// the way up out of the court: the tree's root over the ledge, two of the gallery's stones for treads, and
// a spring that falls from one to the other. The raiders fear the tree, so its supper stands up there, on a
// paving stone the root holds
const CLIMB = [
  [680, 'field-climb', 136 - 212],
  [626, 'field-spring', 184 - 206 - 16],
  [712, 'field-tray', 9],
  [676, 'squirrel', 83],
];

// the library, whole: somebody still keeps its door, though the raiders' derrick stands on its terrace
const LIBRARY = [
  behindAt('field-library', 792, 154, 32),
  [768, 'field-lotus-pot'],
  [816, 'field-lotus-pot'],
  [792, 'field-garland', 58],
  [736, 'monitor-off'],
  kit('lip-0', 746),
  [870, 'field-crane'],
  kit('lip-1', 860),
  kit('lip-2', 910),
  [900, 'field-brink', 200 - 203],
];

// under it the vaults it stands on, a lamp left burning in one, the day in the other
const CROFTS = [
  behindAt('field-croft-wall', 808, 208, 32),
  behindAt('field-kit-back-vault-lit', 772, 200, 32),
  behindAt('field-croft-day', 836, 204, 32),
  [787, 'field-bundle', CROFT],
];

// under the terrace's brink the vault goes on into a court that sank, and on under the raiders' stage
const PIT = [
  behindAt('field-pit', 1026, 212, 0),
  // what is left of a post of the old spans, its foot in the water
  [988, 'field-span-post-lean', 3],
  [962, 'frog-off'],
  kit('fern-2', 1031),
];

// the stage, up to the gallery's end pavilion, whose door is still whole: the evening he is going to stands
// in it. Its gutter still runs, into the temple's own basin on the raiders' boards
const STAGE = [
  behindAt('field-undercourt', 1133, 216, 64),
  behindAt('field-breach', 1116, 172, 64),
  behindAt('field-lookout-props', 1061, 146, 40),
  [1115, 'field-trestle', 120 - 216],
  [1142, 'field-basin', 124 - 128],
  [1047, 'field-krama', 184 - 16 - 74],
  [1062, 'field-drongo-west', 144 - 60],
  [1138, 'field-kit-leaves-2'],
  behindAt('roofs-blind-window', 1220, 200, 64),
  // the first wall of the roofs, whose other half their own zone lays
  [1277, 'roofs-joint-wall', 184 - 48 - 216],
];

export const FIELD_EAST = [...CLIMB, ...LIBRARY, ...CROFTS, ...PIT, ...STAGE];
