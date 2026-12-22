import { boatIn } from '../ambushes.js';
import { lampOn } from './22-sambor-prei-kuk-lights.js';
import { RAFT_DRESS } from './22-sambor-prei-kuk-raft-dress.js';

// two brick rafts on one rope, a jump apart, from the forest's landing to the causeway's
export const OLD_MOAT = {
  label: 'The Old Moat',
  scene: 'raft',
  screens: 2.875,
  tiles: 'sp-forest',
  materials: [[952, 1300, 'sp-moat']],
  // the forest's shore heaves up on the way in, where the raiders hauled a canoe out, and once more,
  // higher, past the trunk; it goes down to the landing in two steps. The far bank steps up off the
  // landing onto a hump of laterite and down again to the causeway's foot
  ground: [
    [-300, 0],
    [-280, 0],
    [-280, 8],
    [-200, 8],
    [-200, 0],
    [-152, 0],
    [-152, 8],
    [-144, 8],
    [-144, 16],
    [-96, 16],
    [-96, 8],
    [-72, 8],
    [-72, 0],
    [1000, 0],
    [1000, 8],
    [1032, 8],
    [1032, 16],
    [1080, 16],
    [1080, 8],
    [1096, 8],
    [1096, 0],
    [1104, 0],
  ],
  lake: [88, 952],
  wash: 'teal',
  egrets: 0,
  landing: 72,
  piers: ['spStageNear', 'spStageFar'],
  boats: ['spBrickRaft', 'spRaft'],
  raiderBoat: 'spCanoe',
  dress: RAFT_DRESS,
  // the lamp in the far bank's niche, on the stones round it
  lights: [lampOn('niche', 1050, -20, { strength: 0.45 })],
  // the first canoes come from behind, where a phone's buttons hide nothing; the others from both ends
  waves: [
    { ...boatIn(['knife', 'sling']), at: 290, from: 'left' },
    { ...boatIn(['knife', 'assassin']), at: 430 },
    { ...boatIn(['hauler', 'shield', 'grunt']), at: 520 },
  ],
};
