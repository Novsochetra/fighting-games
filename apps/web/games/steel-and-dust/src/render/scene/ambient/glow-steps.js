import { drawFx } from './fx-sprite.js';
import { drawPrints } from './glow-prints.js';

const STEPPING = new Set(['walk', 'run']);
const FRAME_TICKS = 3;

export function steppersIn(effect, { game, cameraX }) {
  const left = game.camera.x - cameraX;
  const onSpan = (x) => effect.spans.some(([from, to]) => x >= from && x < to);

  return (game.fighters ?? []).filter(
    (fighter) => STEPPING.has(fighter.state) && !fighter.airborne && onSpan(fighter.x - left),
  );
}

export function drawGlowSteps(painter, { effect, tick, cameraX, sprites, game }) {
  if (!game) {
    return;
  }

  steppersIn(effect, { game, cameraX }).forEach((fighter, index) => {
    const frame = Math.floor(tick / FRAME_TICKS + index * 2) % effect.frames.length;
    const name = effect.frames[frame];
    const width = sprites?.[name]?.image?.width ?? 0;
    const x = fighter.x - game.camera.x - width / 2;

    // on bright wet sand light added on hardly shows, so a road may lay its rings on as they are
    const look = { alpha: effect.alpha ?? 1, ...(effect.blend && { blend: effect.blend }) };
    drawFx(painter, sprites, name, { x, y: fighter.y - (effect.lift ?? 4), ...look });

    if (effect.trail) {
      drawPrints(painter, { fighter, trail: effect.trail, tick, game, sprites, look });
    }
  });
}
