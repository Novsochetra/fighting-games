import { ON_SHADOW, animated, beats, frames } from './sambor-prei-kuk-dress-kit.js';

const WIND = '0112332100';

// the Moat and Causeway's own pieces (concepts/stages/sambor-prei-kuk/scripts/sp_zone_moat*.py)
export const MOAT_PIECES = {
  // the wall it grew through goes on down behind the ground's own steps
  'mo-exit-tree': { sink: 16 },
  'mo-exit-roots': { sink: 54 },
  'mo-exit-crown': animated(beats('mo-exit-crown', '00123321'), 13),
  // the sugar palm over the broken span: its trunk, its head in the wind and its root fibres
  'mo-palm': {},
  'mo-palm-foot': {},
  'mo-palm-crown': animated(beats('mo-palm-crown', '00123321'), 14),
  'mo-bamboo': ON_SHADOW,
  // the court's bay: its back wall goes on down behind the floor
  'mo-bay': { sink: 4 },
  'mo-pier-west': {},
  'mo-pier-east': {},
  'mo-lip': {},
  'mo-face-court': {},
  'mo-face-landing': {},
  'mo-lotus-turned': ON_SHADOW,
  'mo-nest-tree': ON_SHADOW,
  'mo-fern': {},
  'mo-tread-chips': {},
  'mo-tread-moss': {},
  'mo-slab-west': {},
  'mo-slab-east': {},
  'mo-quay-arch': {},
  'mo-coping-fallen': { sink: 2 },
  'mo-pads': {},
  'mo-heap': ON_SHADOW,
  'mo-stump': {},
  'mo-walk-shade': {},
  'mo-spout': animated(frames('mo-spout', 4), 6),
  'mo-niche': animated(frames('mo-niche', 4), 9),
  'mo-culvert-flame': animated(frames('mo-culvert-flame', 4), 8),
  'mo-oil-lamp': animated(frames('mo-oil-lamp', 3), 8, ON_SHADOW),
  'mo-dove': animated(beats('mo-dove', '00000100020011'), 26, { sink: 1 }),
  'mo-hare': animated(beats('mo-hare', '00000100011000'), 22, { sink: 1 }),
  'mo-candle-row': animated(frames('mo-candle-row', 4), 8, ON_SHADOW),
  'mo-pots': animated(frames('mo-pots', 8), 9, ON_SHADOW),
  'mo-incense': animated(frames('mo-incense', 8), 10, ON_SHADOW),
  'mo-grass-sway': animated(beats('mo-grass-sway', WIND), 11, ON_SHADOW),
  'mo-reeds-sway': animated(beats('mo-reeds-sway', WIND), 13, ON_SHADOW),
  'mo-creeper': animated(beats('mo-creeper', WIND), 15),
};
