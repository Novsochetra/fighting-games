import { HER_LIGHT, LURE_FOLLOWERS } from '../../art/lure-colors.js';
import { clamp } from '../../lib/math.js';
import { BAT_SHAPES } from './ambient/bat-shapes.js';
import { drawFx } from './ambient/fx-sprite.js';
import { trait } from './ambient/motion.js';
import { drawGlow } from './lure-stamps.js';

const [, HAZE, PALE, BRIGHT, HEART] = HER_LIGHT;
const FRAMES = 4;
const FRAME_TICKS = 7;
// where her heart lies in her pictures: [from the end she goes to, row] as she drifts to the right,
// and [column, row] as she waits
const HEART_AT = { drift: [8, 11], wait: [11, 8] };

const CORE = { name: 'her-core', width: 27, height: 27, power: 1.1, ramp: HER_LIGHT };

const MOTHS = 6;
// a near one and a farther one: [the road's own picture of it, if it has one, that picture's middle, from
// the middle between the two]. They share one flight and each only sways a little in it, or they would
// meet and make one ragged line
const BATS = [
  { name: 'pass-bat', left: 12, top: 8, across: -13, down: -6 },
  { name: 'pass-bat-far', left: 7, top: 5, across: 13, down: 7 },
];
const BAT_FRAMES = 6;
const THIRD_OF_A_BEAT = 2;

const frameAt = (time) => Math.floor(time / FRAME_TICKS) % FRAMES;

// where she was: a thread that thins, sways the more the older it is, and goes out in beads
export function trailBeads({ trail, time }) {
  const count = trail.length;

  return trail.flatMap(({ x, y }, i) => {
    const share = (i + 1) / count;
    const age = count - i;
    const isOut = share < 0.6 && trait(i + Math.floor(time / 6), 3) > share + 0.25;
    const sway = Math.sin(age * 0.55 - time * 0.11) * 0.22 * age;
    const size = share > 0.8 ? 3 : 1 + Number(share > 0.45);

    return isOut ? [] : [{ x, y: y + sway, size, share }];
  });
}

function drawTrail(painter, lure) {
  for (const { x, y, size, share } of trailBeads(lure)) {
    painter.use(share > 0.55 ? PALE : HAZE).alpha(lure.glow * 0.75 * share ** 1.4);
    painter.rect(x - (size >> 1), y - (size >> 1), size, size);
  }
}

// what hangs under her ends on the floor
const shownOver = (floor, top, height) => Math.min(1, Math.max(0, (floor + 2 - top) / height));

// where a picture of her lies with its heart on her: turned round as she drifts to the left
function drawStreaming(painter, sprites, { x, y, heading, time, glow }) {
  const name = `her-light-${frameAt(time)}`;
  const width = sprites?.[name]?.image?.width ?? 0;
  const [fromEnd, row] = HEART_AT.drift;
  const flip = heading < 0;
  const heart = flip ? fromEnd : width - 1 - fromEnd;

  return drawFx(painter, sprites, name, { x: x - heart, y: y - row, alpha: glow, flip });
}

function drawWaiting(painter, sprites, { x, y, time, glow, floor = Infinity }) {
  const name = `her-wait-${frameAt(time)}`;
  const height = sprites?.[name]?.image?.height ?? 1;
  const [column, row] = HEART_AT.wait;
  const shown = shownOver(floor, y - row, height);

  return drawFx(painter, sprites, name, { x: x - column, y: y - row, alpha: glow, shown });
}

// the same in code: a soft core, a heart of light and a few strands that hang and curl under it
function drawPlain(painter, { x, y, time, glow }) {
  drawGlow(painter, { ...CORE, x, y, alpha: glow });
  painter.use(BRIGHT).alpha(glow * 0.9);
  painter.rect(x - 2, y - 1, 5, 3).rect(x - 1, y - 2, 3, 5);
  painter.use(HEART).alpha(glow);
  painter.rect(x - 1, y - 1, 3, 3);

  painter.use(PALE);
  for (let row = 3; row < 13; row++) {
    const curl = Math.sin(row * 0.5 - time * 0.09) * row * 0.22;
    painter.alpha(glow * 0.6 * (1 - row / 13)).rect(x + curl, y + row, row < 7 ? 2 : 1, 1);
  }
}

function drawMoths(painter, sprites, { x, y, time, glow }) {
  painter.use(LURE_FOLLOWERS.moth);
  for (let i = 0; i < MOTHS; i++) {
    const far = 8 + i * 3;
    const mothX = x + Math.sin(time * (0.043 + i * 0.011) + i * 2.1) * far;
    const mothY = y - 3 + Math.sin(time * (0.067 + i * 0.008) + i) * (6 + i * 2);
    const beat = (time >> 2) + i;
    const box = { x: mothX - 2, y: mothY - 2, alpha: glow, blend: 'source-over' };

    if (!drawFx(painter, sprites, `moth-${beat % FRAMES}`, box)) {
      painter.alpha(glow * 0.85).rect(mothX, mothY, beat % 2 ? 2 : 1, beat % 2 ? 1 : 2);
    }
  }
}

export function batSpots({ trail: [from], time, heading }) {
  const x = from.x - clamp(heading, -1, 1) * 24 + Math.sin(time * 0.05) * 11;
  const y = from.y - 9 + Math.sin(time * 0.12) * 4;

  return BATS.map(({ across, down }, i) => ({
    x: Math.round(x + across + Math.sin(time * 0.067 + i * 2.4) * 3),
    y: Math.round(y + down + Math.sin(time * 0.09 + i * 2) * 1.5),
    frame: ((time >> 2) + i * THIRD_OF_A_BEAT) % BAT_FRAMES,
  }));
}

function drawBats(painter, sprites, lure) {
  if (!lure.trail.length) {
    return;
  }

  const { glow } = lure;
  painter.use(LURE_FOLLOWERS.bat).alpha(Math.min(1, glow * 1.2));
  batSpots(lure).forEach(({ x, y, frame }, i) => {
    const { name, left, top } = BATS[i];
    const box = { x: x - left, y: y - top, alpha: glow, blend: 'source-over' };
    if (drawFx(painter, sprites, `${name}-${frame}`, box)) {
      return;
    }

    for (const [wingX, wingY, width, height] of BAT_SHAPES.small.poses[(frame + i) & 1]) {
      painter.rect(x + wingX, y + wingY, width, height);
    }
  });
}

export function drawFollowers(painter, sprites, lure) {
  drawBats(painter, sprites, lure);
  drawMoths(painter, sprites, lure);
  painter.alpha(1);
}

export function drawHer(painter, sprites, lure) {
  const spot = { ...lure, x: Math.round(lure.x), y: Math.round(lure.y) };
  const { context } = painter;

  context.save();
  context.globalCompositeOperation = 'lighter';
  drawTrail(painter, lure);
  const draw = lure.streams ? drawStreaming : drawWaiting;
  if (!draw(painter, sprites, spot)) {
    drawPlain(painter, spot);
  }

  context.restore();
  painter.alpha(1);
}
