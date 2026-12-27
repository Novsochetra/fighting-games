import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { isDrawable } from './ride-art.js';

// a bird sat on a shaft layer (`flies`) takes off once the ride brings its spot to a row of the
// screen (`at`), and goes `dx` and `dy` for every pixel the ride scrolls on from there, so it
// leaves the same way at any speed and on every play
export function flightOf(layer, { top, direction }) {
  if (!layer.flies) {
    return { x: 0, y: 0, flying: false };
  }

  const { at, dx = 0, dy = 0 } = layer.flies;
  const passed = Math.max(0, direction > 0 ? top - at : at - top);

  return { x: Math.round(dx * passed), y: Math.round(dy * passed), flying: passed > 0 };
}

// what the heroes break through on their way (`bursts`): its `frames`, one for every `step` pixels the ride scrolls on
// from where it has brought the layer's top to the row `at`, and nothing before and after
export function burstFrame({ frames, bursts }, { top, direction }) {
  const passed = direction > 0 ? top - bursts.at : bursts.at - top;

  return passed < 0 ? null : (frames[Math.floor(passed / bursts.step)] ?? null);
}

// the picture a shaft layer shows: one of its `frames` every `period` ticks (a rope's end
// swinging), or, for a bird, its first frame sat still and the others in flight
export function layerPicture(layer, { tick, flying }) {
  const frames = layer.frames ?? [];
  if (!frames.length) {
    return layer.picture;
  }

  const beat = Math.floor(tick / (layer.period ?? 8));
  const playing = layer.flies ? frames.slice(1) : frames;
  const frame = layer.flies && !flying ? frames[0] : playing[beat % playing.length];

  return isDrawable(frame) ? frame : layer.picture;
}

export function driftLefts(layer, image, tick) {
  const { width } = image;
  const slid = (((Math.round(tick * layer.drift) + (layer.x ?? 0)) % width) + width) % width;
  const count = Math.ceil(VIEW_WIDTH / width) + 1;

  return Array.from({ length: count }, (_, i) => slid - width + i * width);
}

// a layer with `fade` ([in from, in to, out from, out to], shares of the ride) comes in and goes
// out again over the ride, so it is not on screen as the ride starts or ends; one that is nothing but
// light says how it is laid on (`blend`)
export function fadeOf(layer, progress) {
  if (!layer.fade) {
    return 1;
  }

  const [inFrom, inTo, outFrom, outTo] = layer.fade;
  const coming = clamp((progress - inFrom) / Math.max(inTo - inFrom, 1e-6), 0, 1);
  const going = clamp((outTo - progress) / Math.max(outTo - outFrom, 1e-6), 0, 1);

  return Math.min(coming, going);
}
