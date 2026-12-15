import { COURT_DRESS } from './20-banteay-srei-court-dress.js';
import { cover } from './20-banteay-srei-tells.js';

export const SANCTUARY_COURT = {
  boss: 'pheh',
  bossWaitsAt: 200,
  label: 'Sanctuary Court',
  scene: 'court',
  tiles: 'bs-terrace',
  ground: [
    [-300, 16],
    [248, 16],
    [248, 24],
    [264, 24],
    [264, 32],
    [384, 32],
  ],
  platforms: [
    { at: 140, width: 48, top: 48, kind: 'bsLintel48Low' },
    { at: 196, width: 48, top: 80, kind: 'bsLintel48Mid' },
  ],
  covers: [cover(108, 'courtPediment')],
  dress: COURT_DRESS,
};
