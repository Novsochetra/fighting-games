import { holding, playing, still } from './phnom-banan-dress-make.js';

// it sits (0), scratches its head (1), eats a banana (2)
const MACAQUE = { pictures: 'st-macaque', period: 26, sink: 1 };

// the naga stair's own dressing, cut by concepts/stages/phnom-banan/scripts/pb_zone_stair_*.py
export const PHNOM_BANAN_STAIR_SCENE_DRESS = {
  ...still('st-naga-first st-naga-last st-naga-bridge', { behind: true, anchor: 'left' }),
  ...still('st-gallery', { behind: true, anchor: 'left', sink: 2 }),
  ...still(`st-frangipani st-frangipani-old st-shelter st-toll-bar`, { behind: true, sink: 2 }),
  ...still(`st-finial`, { behind: true, sink: 3 }),
  // these are let into the wall under a landing, from as far under its walk line as they are lifted
  ...still('st-vine st-spout st-wall-roots'),
  ...still('st-lamp-niche', { lit: [[13, 14]] }),
  ...still('st-buttress'),
  ...playing('st-cooking-fire', 4, 6, { behind: true, sink: 1, lit: [[27, 45]] }),
  ...holding('st-macaque-sit', [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1], MACAQUE),
  ...holding('st-macaque-eat', [2, 2, 2, 2, 0, 0, 2, 2, 0, 1], MACAQUE),
};
