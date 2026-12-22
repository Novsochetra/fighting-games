import { ON_SHADOW, animated, beats } from './sambor-prei-kuk-dress-kit.js';

// the Dry Forest's own later pieces (concepts/stages/sambor-prei-kuk/scripts/sp_zone_forest_*.py)
export const FOREST_PIECES = {
  // set into a face, their tops 6 under the walk line
  'fo-mass-h': {},
  'fo-mass-i': {},
  'fo-mass-j': {},
  'fo-mass-k': {},
  'fo-mass-l': {},
  // the head of the clump goes over in the wind and back
  'fo-bamboo': animated(beats('fo-bamboo', '0123'), 46, ON_SHADOW),
  'fo-liana': {},
  // on the liana: a weaver bird looks about, clings to its nest, goes in and comes out
  'fo-weavers': animated(beats('fo-weavers', '0001000123345555543230010'), 13),
  // the broken end of the tunnel's back wall
  'fo-jamb': {},
  // the trunk by the way in
  'fo-fallen': ON_SHADOW,
  // the tree they tap: its roots' ends go into the ground
  'fo-resin-tree': { sink: 8 },
  // the bank behind the first steps, and the jar the resin tappers hang by their lamp on its ledge
  'fo-rise': {},
  'fo-tap-jar': {},
  // no two of its candles' flames in step
  'fo-spirit-house': animated(beats('fo-spirit-house', '01234567'), 7, ON_SHADOW),
  // dark leaves for flames to be seen against
  'fo-bush-a': ON_SHADOW,
  'fo-bush-b': ON_SHADOW,
  // the raiders' tent under its flying cloth, their cook fire, and candle ends stuck on a brick
  'fo-camp-tent': animated(beats('fo-camp-tent', '012345'), 9, ON_SHADOW),
  'fo-camp-fire': animated(beats('fo-camp-fire', '012345'), 7, ON_SHADOW),
  'fo-stubs': animated(beats('fo-stubs', '012'), 9, ON_SHADOW),
  // let fall on the way through their camp
  'fo-spill': ON_SHADOW,
  // hauled up on the shore they leave by
  'fo-canoe': ON_SHADOW,
  // the pair in the shade of the last trees
  'fo-oxen': animated(beats('fo-oxen', '0011200110033443311'), 34, { sink: 1 }),
  // the lamps of the creek's cave, their frames and flames plain in their own glow
  'fo-niche': animated(beats('fo-niche', '0123'), 8),
  'fo-lantern-post': animated(beats('fo-lantern-post', '012345'), 16, { sink: 2 }),
  // in the sun: long still but for its tail's tip, then its tongue out twice, then its head up
  'fo-monitor': animated(beats('fo-monitor', '00010002000134300010200055655600'), 11, ON_SHADOW),
  // its twig, 13 rows down it, lies on the snag's limb
  'fo-bee-eater': animated(beats('fo-bee-eater', '0000100200030001002'), 14, { sink: -4 }),
  // walks and pecks; the dove is kept for the sign of a raider in hiding
  'fo-hoopoe': animated(beats('fo-hoopoe', '0001100023233202'), 15),
};
