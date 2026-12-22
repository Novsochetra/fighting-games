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

// it rises out of the dark and sinks back into it, never popping on or off; what comes in from off the
// screen (`solid`, a bird) is whole all the way
const fadeOf = (share) => Math.min(1, share * 6, (1 - share) * 6);
const coverOf = ({ alpha = 1, solid }, share) => (solid ? alpha : alpha * fadeOf(share));

export function trailRuns(trail, { game, cameraX }) {
  if (!trail.near) {
    return true;
  }

  const hero = game?.player;
  const offset = hero ? hero.x - (game.camera.x - cameraX) : -Infinity;

  return offset >= trail.near[0] && offset <= trail.near[1];
}

// a bird beats its wings through its `frames`, `period` ticks each
const spriteOf = ({ sprite, frames, period = 8 }, tick) =>
  frames ? frames[Math.floor(tick / period) % frames.length] : sprite;

// light is added onto the picture; a painted bird is laid on as it is (`blend: 'source-over'`), and
// one far off keeps to its plate's pace (`parallax`); a leaf comes down as it goes (`falls`, in rows)
function drawTrail(painter, trail, { tick, cameraX, sprites }) {
  const at = trailAt(trail, tick);
  const sprite = spriteOf(trail, tick);
  const image = sprites?.[sprite]?.image;
  if (!at || !image) {
    return;
  }

  const x = at.x - cameraX * (trail.parallax ?? 1) - image.width / 2;
  if (x < VIEW_WIDTH && x + image.width > 0) {
    const alpha = coverOf(trail, at.share);
    const y = trail.y + (trail.falls ?? 0) * at.share;
    drawFx(painter, sprites, sprite, { x, y, alpha, flip: at.flip, blend: trail.blend });
  }
}

export function drawSeaTrails(painter, { effect, tick, cameraX, sprites, game }) {
  for (const trail of effect.trails.filter((each) => trailRuns(each, { game, cameraX }))) {
    drawTrail(painter, trail, { tick, cameraX, sprites });
  }
}
