import { WING_SHADOW } from '../../../data/wing-shadow.js';
import { VIEW_WIDTH } from '../../../config.js';
import { flightFrame, flightPath } from '../../tiles/tile-taking-off.js';
import { drawFx } from './fx-sprite.js';

const REST_TICKS = 46;
const BEAT = 5;
// each goes a moment after the one beside it
const APART = 4;

// how long ago the flock was startled, or null while it sits: the birds go before the shadow comes
function startledFor({ wingShadow, tickCount }) {
  return wingShadow ? tickCount - (wingShadow.from - WING_SHADOW.wait) : null;
}

function placeOf(bird, { effect, since }) {
  const leap = effect.frames.length - effect.rests - effect.wings;
  const { across, up } = flightPath(effect.flight, since === null ? 0 : since - leap * BEAT);

  return { x: bird.x - across, y: bird.y - up, flip: since === null ? Boolean(bird.flip) : true };
}

function frameOf({ rests, wings }, { frames, ...moment }) {
  const beat = { frames: frames.length, period: BEAT, rests, restPeriod: REST_TICKS, wings };

  return frames[flightFrame(beat, moment)];
}

function drawBird(painter, { place, name, left, sprites }) {
  const { width = 0, height = 0 } = sprites?.[name]?.image ?? {};
  const y = place.y - height;

  if (left > -width && left < VIEW_WIDTH && y > -height) {
    drawFx(painter, sprites, name, { x: left, y, flip: place.flip, blend: 'source-over' });
  }
}

// birds on a beam of the scenery (`parallax` and `shiftX` are its layer's), painted facing right; as the
// zone's wide shadow is about to come (`wingShadow`) they all go up to the left and are not seen again. One with
// `frames` of its own, as many as the flock's, sits in its own way
export function drawPerchedFlock(painter, { effect, tick, cameraX, game, sprites }) {
  const startled = game ? startledFor(game) : null;

  effect.birds.forEach((bird, index) => {
    const own = startled - index * APART;
    const since = startled === null || own < 0 ? null : own;
    const place = placeOf(bird, { effect, since });
    const frames = bird.frames ?? effect.frames;
    const name = frameOf(effect, { frames, tick: tick + index * 71, since });
    const left = place.x + effect.shiftX - cameraX * effect.parallax;

    drawBird(painter, { place, name, left, sprites });
  });
}
