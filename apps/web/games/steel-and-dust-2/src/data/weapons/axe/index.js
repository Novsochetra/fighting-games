import { WEAPON_COLORS } from '../../../art/weapon-colors.js';
import { normalizeMoves } from '../../moves/define-move.js';
import { AXE_STRING_MOVES } from './string-moves.js';
import { AXE_HEAVY_MOVES } from './heavy-moves.js';
import { AXE_AIR_MOVES } from './air-moves.js';

export const AXE = {
  name: 'Axe',
  spriteRow: 3,
  durability: 26,
  trailColor: WEAPON_COLORS.axe.trail,
  hitSound: 'heavy',
  sparkColor: WEAPON_COLORS.axe.spark,
  bladed: false,
  guardPose: { frontArm: 1.35, frontForearm: -0.95, weaponAngle: -2.4 },
  description: 'Slow and brutal. Ground Smash ignores hits and sends shockwaves.',
  moves: normalizeMoves({ ...AXE_STRING_MOVES, ...AXE_HEAVY_MOVES, ...AXE_AIR_MOVES }),
};
