import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';

const FRAMES = ['steam-wisp-0', 'steam-wisp-1', 'steam-wisp-2', 'steam-wisp-3'];
const FRAME_TICKS = 8;
const SECOND = { beside: 10, lag: FRAME_TICKS };

// a pixel higher halfway through each frame, so the steam climbs rather than flickers in place
export function wispFrame(tick, lag = 0) {
  const time = tick + lag;

  return {
    name: FRAMES[Math.floor(time / FRAME_TICKS) % FRAMES.length],
    rise: time % FRAME_TICKS >= FRAME_TICKS / 2 ? 1 : 0,
  };
}

function drawWisp(painter, { spot, cameraX, sprites, frame, alpha }) {
  const image = sprites?.[frame.name]?.image;
  if (!image) {
    return;
  }

  const x = Math.round(spot.x - cameraX - image.width / 2);
  const box = { x, y: spot.y - image.height - frame.rise, alpha, blend: 'source-over' };
  drawFx(painter, sprites, frame.name, box);
}

export function drawSteamWisps(painter, { effect, tick, cameraX, sprites }) {
  const alpha = effect.alpha ?? 0.8;
  for (const spot of effect.emitters) {
    if (Math.abs(spot.x - cameraX - VIEW_WIDTH / 2) > VIEW_WIDTH) {
      continue;
    }

    drawWisp(painter, { spot, cameraX, sprites, frame: wispFrame(tick), alpha });
    if (spot.pair) {
      const aside = { ...spot, x: spot.x + SECOND.beside };
      const frame = wispFrame(tick, SECOND.lag);
      drawWisp(painter, { spot: aside, cameraX, sprites, frame, alpha });
    }
  }
}
