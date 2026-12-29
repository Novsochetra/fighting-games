// the Shrine Cave's own large pictures: ground painted whole and the ways over it, made by
// concepts/stages/phnom-banan/scripts/pb_zone_shrine_*.py
import { playing, still } from './phnom-banan-dress-make.js';

export const PHNOM_BANAN_SHRINE_SETS = {
  ...still(`zs-terraces`, { anchor: 'left' }),
  ...still(`zs-column zs-column-twist zs-column-twin`, { sink: 3 }),
  ...still(`zs-spires-22 zs-spires-34`, { sink: 2 }),
  ...still(`zs-root-a zs-root-b zs-foot zs-foot-tall`),
  ...still(`zs-barrels`, { sink: 1 }),
  ...playing(`zs-lamp`, 4, 7),
  // their flat tops go up behind the roof's rim
  ...still(`zs-tooth-long zs-tooth-pair zs-tooth-short`, { lift: 11, behind: true }),
  ...still(`zs-fern-low`, { lift: 5 }),
  ...still(`zs-drop`),
};

export const PHNOM_BANAN_SHRINE_DECKS = {
  zsShelf112: { file: 'decks/zsShelf112', walk: 2 },
  zsBridge96: { file: 'decks/zsBridge96', walk: 2 },
  zsArch80: { file: 'decks/zsArch80', walk: 2 },
};
