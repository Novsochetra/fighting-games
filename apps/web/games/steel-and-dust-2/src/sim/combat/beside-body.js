import { VIEW_WIDTH } from '../../config.js';

const ASIDE = 60;

// what is written of the last blow at one as tall as the screen stands clear of its body, on the side there
// is more room on
export function besideBody(game, { x }) {
  const middle = game.camera.x + VIEW_WIDTH / 2;

  return x + (x < middle ? ASIDE : -ASIDE);
}
