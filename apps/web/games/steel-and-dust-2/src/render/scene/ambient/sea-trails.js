import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

export function trailAt(trail, tick) {
  const length = Math.abs(trail.to - trail.from);
  const phase = (((tick - (trail.start ?? 0)) % trail.every) + trail.every) % trail.every;
  const travelled = phase * trail.speed;
  if (travelled > length) {
    return null;
  }

  const direction = Math.sign(trail.to - trail.from);

  return { x: trail.from + direction * travelled, flip: direction < 0, share: travelled / length };
}

// it rises out of the dark and sinks back into it, never popping on or off
const fadeOf = (share) => Math.min(1, share * 6, (1 - share) * 6);

export function trailRuns(trail, { game, cameraX }) {
  if (!trail.near) {
    return true;
  }

  const hero = game?.player;
  const offset = hero ? hero.x - (game.camera.x - cameraX) : -Infinity;

  return offset >= trail.near[0] && offset <= trail.near[1];
}

export function drawSeaTrails(painter, { effect, tick, cameraX, sprites, game }) {
  for (const trail of effect.trails.filter((each) => trailRuns(each, { game, cameraX }))) {
    const at = trailAt(trail, tick);
    const image = sprites?.[trail.sprite]?.image;
    const x = at && image ? at.x - cameraX - image.width / 2 : null;
    if (x !== null && x < VIEW_WIDTH && x + image.width > 0) {
      const alpha = (trail.alpha ?? 1) * fadeOf(at.share);
      drawFx(painter, sprites, trail.sprite, { x, y: trail.y, alpha, flip: at.flip });
    }
  }
}
