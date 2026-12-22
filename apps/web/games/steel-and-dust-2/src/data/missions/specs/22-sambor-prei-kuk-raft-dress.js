// a piece raised this far over the lake's bed stands with its foot on the water line
const AFLOAT = 120;
// one that is broken off below stands deeper in it
const SUNK = 112;
// its reflection, 18 rows tall, hangs from the water line
const MIRRORED = AFLOAT - 18;
// the fish that leaps in the open water has its water line four rows up its picture
const LEAPING = AFLOAT - 4;
// the rope hangs at the row of the blocks on the rafts' posts, 16 over their decks
const ROPE = 146;

const passing = (x, name, raise) => [
  [x, `pass-${name}`, raise],
  [x, `pass-${name}-wet`, MIRRORED],
];

export const RAFT_DRESS = [
  // what is left of an older crossing, and of a tower that went in with it
  ...passing(232, 'lotus', AFLOAT),
  ...passing(316, 'stump-low', SUNK),
  ...passing(382, 'stump-mid', SUNK),
  ...passing(462, 'post', SUNK),
  ...passing(566, 'pinnacle', SUNK),
  ...passing(634, 'lotus-seed', AFLOAT),
  [684, 'raft-leap', LEAPING],
  ...passing(724, 'stump-tall', SUNK),
  ...passing(786, 'snag', AFLOAT),
  ...passing(858, 'lotus', AFLOAT),
  // the ferry's rope, from the near landing's post to the far one's, through the blocks on the rafts
  [530, 'pass-rope', ROPE],
  // the far bank: its own stones down to the water, lotus at its foot, a block fallen off its lip, a
  // lamp in a niche of its face, roots and creepers of every length down it, grass and stones on it
  [1046, 'pass-bank', -48],
  ...passing(930, 'lotus-young', AFLOAT),
  [1006, 'mo-laterite'],
  [972, 'hang-root-24', -30],
  [990, 'hang-creep-32', -38],
  [1000, 'wall-root-c', -2],
  [1022, 'fo-grass-low'],
  [1032, 'wall-root-b', -4],
  [1046, 'pass-block'],
  [1050, 'raft-niche', -42],
  [1066, 'mo-grass'],
  [1076, 'hang-creep-24', -30],
  [1090, 'fo-grass-low'],
  // and what lives on it: an egret on a stump and one on the snag's nest, a kingfisher on the post,
  // frogs on the lotus, dragonflies over it
  [307, 'egret-small', 163],
  [455, 'kingfisher-small', 186],
  [783, 'egret-small', 203],
  [222, 'frog', 131],
  [876, 'frog', 127],
  [248, 'dragonfly', 152],
  [640, 'dragonfly', 156],
  [876, 'dragonfly', 150],
];
