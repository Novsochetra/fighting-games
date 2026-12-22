import { hideIn } from '../ambushes.js';
import { GULL_TELL, cover } from './19-koh-rong-life.js';
import { VILLAGE_DRESS } from './19-koh-rong-village-dress.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: GULL_TELL });

export const STILT_VILLAGE = {
  label: 'Stilt Village',
  scene: 'village',
  screens: 3,
  tiles: 'kr-village',
  ground: [
    [-300, 0],
    [208, 0],
    [208, 16],
    [528, 16],
    [528, 0],
    [768, 0],
    [768, 8],
    [784, 8],
    [784, 16],
    [1152, 16],
  ],
  moats: [
    [-252, -136, 'pool'],
    [208, 304, 'pool'],
  ],
  platforms: [
    { at: -224, width: 36, top: 0, kind: 'krPunt' },
    { at: -176, width: 36, top: 0, kind: 'krPunt' },
    { at: 56, width: 48, top: 32, kind: 'tile', depth: 16 },
    { at: 216, width: 34, top: 48, kind: 'krHangDeck32' },
    { at: 264, width: 34, top: 48, kind: 'krHangDeck32' },
    { at: 222, width: 36, top: 0, kind: 'krPunt' },
    { at: 262, width: 36, top: 0, kind: 'krPunt' },
    { at: 528, width: 16, top: 32, kind: 'tile', depth: 16 },
    { at: 544, width: 16, top: 48, kind: 'tile', depth: 16 },
    { at: 560, width: 160, top: 64, kind: 'tile', depth: 16 },
  ],
  covers: [
    [150, 'hide-traps', cover(39, 44, { stir: true, sprung: 'sprung-traps' })],
    [360, 'hide-sail', cover(41, 48, { stir: true, sprung: 'sprung-sail', rise: 12 })],
    [470, 'hide-jars', cover(38, 40, { stir: true })],
  ],
  dress: VILLAGE_DRESS,
  breakables: [
    [24, 'basket'],
    [80, 'jar', 'top'],
    [420, 'crate'],
    [640, 'jar', 'top'],
    [700, 'basket'],
    [820, 'crate'],
    [1100, 'jar'],
  ],
  waves: [
    { ...hide(['assassin', 'knife', 'sentry', 'grunt'], 150), at: 100 },
    // the sail and the jars stand on the square together: each play a raider hides behind one of
    // them, the next wave's behind the other or walking in
    { ...hide(['assassin', 'knife', 'jackal', 'sling'], [360, 470]), at: 330 },
    { ...hide(['assassin'], [470, 360]), at: 440 },
    { kinds: ['assassin', 'shield', 'bomber', 'knife'], at: 900 },
  ],
};
