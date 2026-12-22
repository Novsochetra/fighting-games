import { VIEW_WIDTH } from '../../../config.js';
import { drawFx } from './fx-sprite.js';
import { MARGIN, TAU, trait, wrapX } from './motion.js';

const SALT = 6200;
const TRAVEL = VIEW_WIDTH + MARGIN * 2;
const FLAP_TICKS = 4;

// a bird's pass over the screen: which way it heads, how long its swoops are and where the first
// one touches the water; it is away between two passes
function passOf({ speed, every }, bird, tick) {
  const time = tick + bird * Math.round(every / 2.7);
  const seed = Math.floor(time / every) * 31 + bird + SALT;
  const travelled = wrapX(time, every) * speed * (0.85 + trait(seed, 1) * 0.3);

  return travelled > TRAVEL
    ? null
    : {
        travelled,
        direction: trait(seed, 2) < 0.7 ? 1 : -1,
        swoop: 130 + trait(seed, 3) * 90,
        start: trait(seed, 4) * TAU,
      };
}

// a bird that hunts over a stretch of its zone (`reach`, on a layer of its `parallax`): up and down it
// for ever, the birds spread along it, so that whoever sails along the water passes them by
function huntOf({ reach, speed, count, parallax = 1 }, bird, { tick, cameraX }) {
  const seed = bird + SALT;
  const [from, to] = reach;
  const apart = (to - from) / count;
  const travelled = tick * speed + (bird + trait(seed, 5) * 0.6) * apart;
  const along = wrapX(travelled, to - from);
  const direction = bird % 4 === 3 ? -1 : 1;

  return {
    travelled,
    direction,
    swoop: 130 + trait(seed, 3) * 90,
    start: trait(seed, 4) * TAU,
    x: Math.round((direction > 0 ? from + along : to - along) - cameraX * parallax),
  };
}

function flightOf(effect, bird, { tick, cameraX }) {
  if (effect.reach) {
    return huntOf(effect, bird, { tick, cameraX });
  }

  const pass = passOf(effect, bird, tick);
  if (!pass) {
    return null;
  }

  const { travelled, direction } = pass;

  return { ...pass, x: direction > 0 ? travelled - MARGIN : VIEW_WIDTH + MARGIN - travelled };
}

export function swallowAt(effect, bird, tick, cameraX = 0) {
  const flight = flightOf(effect, bird, { tick, cameraX });
  if (!flight) {
    return null;
  }

  const { x, travelled, direction, swoop, start } = flight;
  const turn = start + (travelled / swoop) * TAU;
  const climb = (1 - Math.cos(turn)) / 2;
  const { row, low, high } = effect;

  return { x, y: row - low - climb * (high - low), direction, isRising: Math.sin(turn) > 0 };
}

// swallows hunting low over the water before the rain: `frames` are wings up and wings down
export function drawSwallows(painter, { effect, tick, cameraX = 0, sprites }) {
  for (let bird = 0; bird < effect.count; bird++) {
    const at = swallowAt(effect, bird, tick, cameraX);
    const beat = Math.floor((tick + bird * 3) / FLAP_TICKS) % effect.frames.length;
    const name = effect.frames[at?.isRising ? beat : 0];
    const image = sprites?.[name]?.image;
    if (at && image) {
      const { x, y, direction } = at;
      const box = { x: Math.round(x) - (image.width >> 1), y: Math.round(y) - image.height };
      drawFx(painter, sprites, name, { ...box, blend: 'source-over', flip: direction < 0 });
    }
  }
}
