import { GONG } from '../../../data/gong-bearer.js';
import { DRUM } from '../../../data/wall-soldiers.js';

const quickness = ({ quickened }) => (quickened > 0 ? DRUM.speed : 1);
// a Gong Bearer's third stroke sends the others on faster for a while (bosses/gong-cues.js)
const hurryOf = ({ animTime, hurriedUntil }) => (animTime < hurriedUntil ? GONG.hurry : 1);

export function walk(fighter, direction, speedFactor) {
  const pace = speedFactor * quickness(fighter) * hurryOf(fighter);
  fighter.vx = direction * fighter.facing * fighter.def.speed * pace;
  fighter.state = 'walk';
  fighter.walkDirection = direction;
}

export function standStill(fighter) {
  fighter.vx *= 0.6;
  fighter.state = 'idle';
}
