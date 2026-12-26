import { clamp } from '../../../../lib/math.js';
import { risenFor } from '../../../../sim/bosses/rising.js';
import { drawFx } from '../fx-sprite.js';
import { placeOnPath } from '../np-paths.js';

const LOOK_TICKS = 85;
const BEAT_TICKS = 6;
// of `stands`: mostly still, a look round, a dip of the bill
const STANDING = [0, 0, 1, 0, 2, 2];

// how far on its way a bird is, 0 while it stands and 1 once it is gone: they go up as the boss
// comes, each a little after the other, and are not back while the fight or its end lasts
export function flownShare(game, { after, late = 0, ticks }) {
  if (!game?.stage || game.stage.waveIndex < 0) {
    return 0;
  }

  if (!game.boss?.def.surfaces) {
    return game.stage.spawnQueue.length > 0 ? 0 : 1;
  }

  return clamp((risenFor(game.boss) - after - late) / ticks, 0, 1);
}

function poseOf({ frames, stands, beat = BEAT_TICKS }, { share, tick, index }) {
  if (share > 0 || !stands) {
    return frames[Math.floor(tick / beat) % frames.length];
  }

  const look = Math.floor(tick / LOOK_TICKS) + index * 2;

  return stands[STANDING[look % STANDING.length]];
}

// where it is before it goes: one that hovers has its middle there, one that stands its foot
function perchOf({ spot, hovers, flip }, { tick, image }) {
  if (!hovers) {
    return { x: spot[0], foot: spot[1], flip: Boolean(flip) };
  }

  const { x, y, direction } = placeOnPath(hovers, tick);

  return { x, foot: y + image.height / 2, flip: direction < 0 };
}

function drawBird(painter, { bird, index }, { effect, game, tick, cameraX, sprites }) {
  const share = flownShare(game, { ...effect, late: bird.late });
  const name = poseOf(effect, { share, tick, index });
  const image = sprites?.[name]?.image;
  if (!image || share >= 1) {
    return;
  }

  const { x, foot, flip: isTurned } = perchOf(bird, { tick, image });
  const [toX, toY] = bird.to;
  const middle = x + (toX - x) * share ** 1.4 - cameraX;
  const up = (foot - toY) * share ** 0.9;
  const flip = share > 0 ? toX < x : isTurned;

  drawFx(painter, sprites, name, {
    x: middle - image.width / 2,
    y: foot - up - image.height,
    blend: 'source-over',
    flip,
  });
}

export function drawTakeOff(painter, air) {
  air.effect.birds.forEach((bird, index) => drawBird(painter, { bird, index }, air));
}
