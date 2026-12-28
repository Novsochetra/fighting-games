import { lerp } from '../../../lib/math.js';
import { wrapX } from './motion.js';
import { cycled, drawStanding } from './bc-draw.js';

// where a bird is on its long line (`from` to `to`, at `speed` px a tick), away again till the next
// `every` ticks; `bob` lifts it a little as it beats
export function flightAt({ from, to, speed, every = 0, start = 0, bob = 0 }, tick) {
  const [x, y] = from;
  const trip = Math.hypot(to[0] - x, to[1] - y) / speed;
  const age = wrapX(tick + start, Math.max(every, Math.ceil(trip)));
  if (age >= trip) {
    return null;
  }

  const share = age / trip;

  return {
    x: lerp(x, to[0], share),
    foot: lerp(y, to[1], share) + Math.round(bob * Math.sin((tick + start) * 0.09)),
    flip: to[0] < x,
  };
}

export function drawFlights(painter, { effect, tick, cameraX, sprites }) {
  const shift = cameraX * (effect.parallax ?? 1);

  for (const bird of effect.birds) {
    const at = flightAt(bird, tick);
    if (at) {
      const name = cycled(bird.frames, tick + (bird.phase ?? 0), bird.period);
      drawStanding(painter, sprites, name, { ...at, x: at.x - shift });
    }
  }
}
