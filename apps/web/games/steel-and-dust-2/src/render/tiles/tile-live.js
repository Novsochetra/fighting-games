import { drawLights } from '../scene/scene-lights.js';
import { tileHash } from './tile-cells.js';
import { drawBolting } from './tile-bolting.js';
import { dartOf } from './tile-darting.js';
import { drawStirring } from './tile-stirring.js';
import { drawTakingOff } from './tile-taking-off.js';
import { drawFleeing } from './tile-fleeing.js';
import { hoverOf } from './tile-hover.js';
import { dressLights } from './tile-dress.js';

const sprungUnder = ({ art, left }, look) =>
  (look.sprungAt ?? []).some((x) => x >= left && x < left + art.image.width);

function wokenOf(piece, look) {
  const { wakes } = piece.art;
  if (wakes === 'sprung') {
    return sprungUnder(piece, look);
  }

  // a lamp that waits to be passed is drawn apart until it is lit
  if (wakes === 'passed') {
    return true;
  }

  return wakes === 'flush' ? look.startled : look.bossAwake;
}

// a piece that wakes with the zone's boss (a face in the wall) is drawn each frame, lit while the
// boss is up; one that wakes as a raider bursts out of cover (`wakes: 'flush'`, grazing oxen
// lifting their heads) shows its waking picture a while after
function drawAwake(context, { piece, look }) {
  const { art, left, top } = piece;
  const woken = wokenOf(piece, look);
  const picture = woken && art.awake?.ready ? art.awake : art;
  context.drawImage(picture.image, left, top);

  if (look.bossAwake && art.lit) {
    const lights = dressLights([piece]);
    drawLights(context, { halo: look.halo, lights, x: 0, tick: look.tick });
  }
}

// a piece that plays its frames (a tuft of grass, a flame, a strip of cloth), each piece on a beat of
// its own; one that bends in the wind (`wind`) plays its later half while a gust blows, or from when its
// zone's boss turns (`wind: 'turned'`)
function drawPlaying(context, { piece, look }) {
  const { art, left, top } = piece;
  const half = Math.ceil(art.frames.length / 2);
  const gusting = art.wind === 'turned' ? look.turned : look.gusting;
  const frames = art.wind
    ? art.frames.slice(gusting ? half : 0, gusting ? undefined : half)
    : art.frames;
  const phase = tileHash(left, top) % (art.period * frames.length);
  const frame = frames[Math.floor((look.tick + phase) / art.period) % frames.length];
  if (!frame?.ready) {
    return;
  }

  const doused = isDoused(piece, look.daybreak);
  const [dx, dy] = hoverOf(piece, look.tick);
  const y = top + dy - dartOf(piece, look);
  context.drawImage(doused ? look.daybreak.out.image : frame.image, left + dx, y);
}

// every fire going out on the same tick would read as a switch thrown, not a morning coming
function isDoused({ art, left, top }, daybreak) {
  if (!daybreak?.out?.ready || !daybreak.pieces.includes(art.dressName) || daybreak.age < 0) {
    return false;
  }

  return daybreak.age >= (tileHash(left, top) % 4) * daybreak.stagger;
}

// birds that burst out of the crowns as a raider bursts out of cover (`flies`: how far they go a
// tick, `dx` and `dy`, for how many `ticks`), playing their frames as they go, unseen till then
function drawFlying(context, { piece, look }) {
  const { art, left, top } = piece;
  const { dx, dy, ticks } = art.flies;
  const age = look.flushAge ?? Infinity;
  if (age >= ticks) {
    return;
  }

  const frame = art.frames[Math.floor(age / art.period) % art.frames.length];
  if (frame?.ready) {
    context.drawImage(frame.image, Math.round(left + dx * age), Math.round(top + dy * age));
  }
}

// a root, vine or rope hung from the sky sways a pixel or two in the air
function drawSwaying(context, { piece, look }) {
  const { art, left, top } = piece;
  const sway = Math.round(1.5 * Math.sin(look.tick / 45 + left * 0.13));
  context.drawImage(art.image, left + sway, top);
}

// a lamp nobody has come by yet (`wakes: 'passed'`) stands unlit in its own picture, its frames the flame
const isUnlit = (piece, look) => piece.art.wakes === 'passed' && !look.burns?.(piece);

const drawUnlit = (context, { piece }) => context.drawImage(piece.art.image, piece.left, piece.top);

const WAYS = [
  [isUnlit, drawUnlit],
  [({ art }) => art.flies, drawFlying],
  [({ art }) => art.bolts && art.frames.length, drawTakingOff],
  [({ art }) => art.flees, drawFleeing],
  [({ art }) => art.stirs, drawStirring],
  [({ art }) => art.frames.length, drawPlaying],
  [({ sways }) => sways, drawSwaying],
  [({ art }) => art.bolts, drawBolting],
  [() => true, drawAwake],
];

export function drawLive(context, { live, look }) {
  for (const piece of live) {
    const [, draw] = WAYS.find(([does]) => does(piece, look));
    draw(context, { piece, look });
  }
}
