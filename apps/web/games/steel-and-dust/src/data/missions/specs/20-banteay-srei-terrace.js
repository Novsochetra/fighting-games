import { TERRACE_DRESS } from './20-banteay-srei-terrace-dress.js';
import { cover, hide } from './20-banteay-srei-tells.js';

export const LIBRARY_TERRACES = {
  label: 'Library Terraces',
  scene: 'terrace',
  screens: 2,
  tiles: 'bs-terrace',
  ground: [
    [-300, 16],
    [288, 16],
    [288, 32],
    [304, 32],
    [304, 48],
    [592, 48],
    [592, 40],
    [608, 40],
    [608, 32],
    [624, 32],
    [624, 24],
    [640, 24],
    [640, 16],
    [768, 16],
  ],
  platforms: [
    { at: 120, width: 48, top: 48, kind: 'bsLintel48Low' },
    { at: 360, width: 48, top: 80, kind: 'bsLintel48Low' },
    { at: 448, width: 96, top: 72, kind: 'tile', depth: 16 },
  ],
  covers: [cover(200, 'crateStack'), cover(408, 'urn'), cover(560, 'crates')],
  dress: TERRACE_DRESS,
  breakables: [
    [60, 'jar'],
    [140, 'jar', 'top'],
    [250, 'basket'],
    [336, 'crate'],
    [384, 'jar', 'top'],
    [500, 'jar', 'top'],
    [680, 'crate'],
  ],
  waves: [
    { ...hide(['lurker', 'knife', 'mantlet', 'sling'], 200), at: 160 },
    { ...hide(['lurker'], 560), at: 440 },
    { kinds: ['breaker', 'firepot', 'mantlet', 'sentry'], at: 440 },
  ],
};
