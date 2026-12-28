import { hashInt, lerp, shareOver, smoothstep } from '../../../lib/math.js';
import { TAU, trait } from './motion.js';
import { cycled, drawStanding } from './bc-draw.js';

function spotOf({ x, y, reach }, seed, leg) {
  const turn = hashInt(seed + leg);

  return [x + (trait(turn, 1) - 0.5) * 2 * reach[0], y + (trait(turn, 2) - 0.5) * 2 * reach[1]];
}

// the two ends of a leg: every `rests`th leg is spent at home, so home is where the one before it
// ends and the one after it begins
function legOf(thing, seed, count) {
  const { x, y, rests = 0 } = thing;
  const end = (leg) => (rests && leg % rests < 2 ? [x, y] : spotOf(thing, seed, leg));

  return [end(count), end(count + 1)];
}

// one goes from spot to spot, a leg in so many ticks, hangs there for the `hover` share of it, and
// weaves as it goes (`weave`); every `rests`th leg it sits on its home, wings shut
export function flutterAt(thing, tick) {
  const { x, y, leg = 90, hover = 0, weave = 0, rests = 0, phase = 0 } = thing;
  const time = tick + phase;
  const count = Math.floor(time / leg);
  if (rests && count % rests === 0) {
    return { x, y, rests: true, flip: false };
  }

  const seed = hashInt(Math.round(x * 31 + y)) % 9973;
  const [start, end] = legOf(thing, seed, count);

  const share = (time % leg) / leg;
  const flying = share < 1 - hover;
  const along = smoothstep(share / (1 - hover));
  const swing = Math.sin((time / 13) * TAU) * weave * (flying ? 1 : 0.3);

  return {
    x: lerp(start[0], end[0], along),
    y: lerp(start[1], end[1], along) + swing,
    rests: false,
    flip: end[0] < start[0],
  };
}

// `gone` is two offsets of the camera: one that goes as the light does fades out between them
export function lastingShare({ gone }, cameraX) {
  if (!gone) {
    return 1;
  }

  return 1 - shareOver(gone, cameraX);
}

export function drawFlutters(painter, { effect, tick, cameraX, sprites }) {
  const shift = cameraX * (effect.parallax ?? 1);

  for (const thing of effect.things) {
    const alpha = lastingShare(thing, cameraX);
    if (alpha > 0) {
      const at = flutterAt(thing, tick);
      const frames = at.rests ? (thing.shut ?? thing.frames) : thing.frames;
      const name = cycled(frames, tick, at.rests ? 24 : thing.period);
      drawStanding(painter, sprites, name, { x: at.x - shift, foot: at.y, flip: at.flip, alpha });
    }
  }
}
