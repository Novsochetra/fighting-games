import { groundTop } from './solid.js';

export const HERO_WIDTH = 10;
export const HERO_HEIGHT = 14;

// over a pit the hero drops in from the top of the view, so a start there can still be tried
export function heroAt(tiles, x) {
  return { x, y: groundTop(tiles, x) ?? 0, vx: 0, vy: 0, onGround: false, facing: 1 };
}

export function heroBox(hero) {
  return {
    left: hero.x - HERO_WIDTH / 2,
    right: hero.x + HERO_WIDTH / 2,
    top: hero.y - HERO_HEIGHT,
    bottom: hero.y,
  };
}
