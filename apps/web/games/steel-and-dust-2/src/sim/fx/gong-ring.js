import { GONG_COLORS } from '../../art/gong-colors.js';
import { addImpact } from './effects.js';
import { addSparks } from './particles.js';

export function addSoundRing(game, { x, y, reach, duration = 26 }) {
  game.effects.push({ kind: 'soundRing', x, y, reach, time: 0, duration });
}

// a blow stopped on the bronze: a bright ring and sparks (block-hit.js sounds its note)
export function ringGong(game, target, { x, y }) {
  addSparks(game, { x, y, count: 9, color: GONG_COLORS.flash, speed: 2.6 });
  addImpact(game, {
    x,
    y,
    big: false,
    color: GONG_COLORS.bright,
    bladed: false,
    direction: -target.facing,
  });
  addSoundRing(game, { x, y, reach: 20, duration: 16 });
}
