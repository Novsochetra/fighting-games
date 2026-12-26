import { clamp } from '../../../../lib/math.js';
import { drawFx } from '../fx-sprite.js';
import { playingFrame } from '../playing-frame.js';

// how many ticks the healing water has been free; Infinity outside that beat, as by then the boss
// lies still and all of it has come
export function ticksFree(boss) {
  if (boss?.yielding?.phase !== 'falseNagaFrees') {
    return Infinity;
  }

  return boss.yielding.time;
}

// how much of a stream has come, 0 to 1 from its top down: it sets out at tick `from` and takes `ticks`
export const cameDown = ({ from, ticks }, time) => clamp((time - from) / ticks, 0, 1);

export function drawSpring(painter, { effect, game, tick, cameraX, sprites }) {
  const time = ticksFree(game?.boss);
  for (const stream of effect.streams) {
    const shown = cameDown(stream.comes, time);
    const name = playingFrame(stream, tick);
    const image = sprites?.[name]?.image;
    if (image && shown > 0) {
      const x = Math.round(stream.x - cameraX) - (image.width >> 1);
      drawFx(painter, sprites, name, { x, y: stream.y, shown, blend: 'source-over' });
    }
  }
}
