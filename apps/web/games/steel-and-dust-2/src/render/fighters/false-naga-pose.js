import { ENEMY_SPRITES } from '../../data/enemies/enemy-sprites.js';
import { FALSE_NAGA_LIES } from '../../data/enemies/false-naga-sheet.js';
import { enemyAnimation } from '../../sim/enemy-animation.js';
import { spriteSize } from './enemy-sprites.js';

const poseOf = (fighter) => enemyAnimation(fighter, ENEMY_SPRITES[fighter.def.sprite]);

export const frameOf = (fighter) => ({
  id: fighter.def.sprite,
  frame: poseOf(fighter),
  x: fighter.x,
  y: fighter.y,
  facing: fighter.facing,
  size: spriteSize(fighter),
});

// how much higher than in its other drawings its coil lies
export function raisedBy(fighter) {
  const [strip, frame] = poseOf(fighter);
  const { frames, raised } = FALSE_NAGA_LIES;

  return strip === FALSE_NAGA_LIES.strip && frames.includes(frame) ? raised : 0;
}
