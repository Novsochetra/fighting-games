import { MOAT_DRESS } from './20-banteay-srei-moat-dress.js';
import { cover, hide } from './20-banteay-srei-tells.js';

export const MOAT_CAUSEWAY = {
  label: 'Moat Causeway',
  scene: 'moat',
  screens: 3,
  tiles: 'bs-moat',
  ground: [
    [-300, 0],
    [296, 0],
    [296, 8],
    [312, 8],
    [312, 16],
    [960, 16],
    [960, 24],
    [976, 24],
    [976, 32],
    [1152, 32],
  ],
  moats: [
    [560, 592, 'pool'],
    [640, 672, 'pool'],
    [720, 768, 'pool'],
    [800, 856, 'pool'],
  ],
  platforms: [
    { at: 96, width: 48, top: 40, kind: 'tile', depth: 16 },
    { at: 408, width: 64, top: 48, kind: 'bsLintel64Low' },
    { at: 632, width: 40, top: 48, kind: 'bsHangDeck40' },
    { at: 720, width: 48, top: 16, kind: 'bsPlankBridge', solid: true },
    // moored low on the water, a step down off the last pier and a jump up onto the far causeway
    { at: 808, width: 40, top: -4, kind: 'bsBoat', solid: true },
    { at: 920, width: 48, top: 56, kind: 'tile', depth: 16 },
  ],
  covers: [cover(150, 'straw'), cover(250, 'cart'), cover(884, 'boat')],
  dress: MOAT_DRESS,
  breakables: [
    [56, 'jar'],
    [120, 'jar', 'top'],
    [348, 'crate'],
    [440, 'jar', 'top'],
    [520, 'basket'],
    [652, 'jar', 'top'],
    [784, 'crate'],
    [944, 'jar', 'top'],
    [1010, 'jar'],
    [1090, 'crate'],
  ],
  waves: [
    { ...hide(['lurker', 'knife', 'grunt', 'sling'], 250), at: 200 },
    { kinds: ['knife', 'mantlet', 'firepot', 'knife'], at: 430 },
    { ...hide(['lurker'], 884), at: 840 },
    { kinds: ['firepot', 'mantlet', 'knife', 'breaker'], at: 1000 },
  ],
};
