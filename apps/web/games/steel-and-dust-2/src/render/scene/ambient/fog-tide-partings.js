import { drawFx } from './fx-sprite.js';
import { drawDisc } from './fog-tide-shape.js';
import { standing } from './fog-tide-waves.js';

const REACH = 18;
const FRAME_TICKS = 4;
const FRAMES = 4;
const WISPS = { width: 80, height: 48 };
// a little below his feet, so the wisps reach into the ground fog
const BELOW = 4;
const FOG = { blend: 'source-over' };
const PUFF = 12;

export function partingFrame(started, fighter, { x, front, tick }) {
  if (Math.abs(x - front) >= REACH) {
    started.delete(fighter);

    return null;
  }

  if (!started.has(fighter)) {
    started.set(fighter, tick);
  }

  const frame = Math.floor((tick - started.get(fighter)) / FRAME_TICKS);

  return frame >= 0 && frame < FRAMES ? frame : null;
}

const startedAt = new WeakMap();

export function drawPartingWisps(painter, { sprites, front, game, tick, alpha }) {
  for (const fighter of (game?.fighters ?? []).filter(standing)) {
    const x = fighter.x - game.camera.x;
    const frame = partingFrame(startedAt, fighter, { x, front, tick });
    if (frame !== null) {
      const box = { ...FOG, x: x - WISPS.width / 2, y: fighter.y + BELOW - WISPS.height, alpha };
      drawFx(painter, sprites, `tide-wisp-${frame}`, box);
    }
  }
}

export function drawPartingPuffs(painter, { front, game, body }) {
  for (const fighter of (game?.fighters ?? []).filter(standing)) {
    const x = fighter.x - game.camera.x;
    if (Math.abs(x - front) < PUFF + 4) {
      painter.use(body).alpha(0.6);
      drawDisc(painter, { x: x + 6, y: fighter.y - 16, radius: PUFF });
      painter.alpha(0.35);
      drawDisc(painter, { x: x - 4, y: fighter.y - 6, radius: PUFF - 4 });
    }
  }
}
