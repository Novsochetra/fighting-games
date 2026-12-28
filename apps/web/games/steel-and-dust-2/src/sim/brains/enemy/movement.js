import { DRUM } from '../../../data/wall-soldiers.js';

const quickness = ({ quickened }) => (quickened > 0 ? DRUM.speed : 1);

export function walk(fighter, direction, speedFactor) {
  fighter.vx = direction * fighter.facing * fighter.def.speed * speedFactor * quickness(fighter);
  fighter.state = 'walk';
  fighter.walkDirection = direction;
}

export function standStill(fighter) {
  fighter.vx *= 0.6;
  fighter.state = 'idle';
}
