import { WEAPON_COLORS } from '../../../art/weapon-colors.js';
import { normalizeMoves } from '../../moves/define-move.js';
import { SWORD_STRING_MOVES } from './string-moves.js';
import { SWORD_HEAVY_MOVES } from './heavy-moves.js';
import { SWORD_AIR_MOVES } from './air-moves.js';

export const SWORD = {
  name: 'Sword',
  spriteRow: 0,
  durability: 40,
  trailColor: WEAPON_COLORS.sword.trail,
  hitSound: 'blade',
  sparkColor: WEAPON_COLORS.sword.spark,
  bladed: true,
  guardPose: { frontArm: 1, frontForearm: -0.2, weaponAngle: -1.25 },
  description: 'Balanced speed and reach. The all-rounder.',
  moves: normalizeMoves({ ...SWORD_STRING_MOVES, ...SWORD_HEAVY_MOVES, ...SWORD_AIR_MOVES }),
};
