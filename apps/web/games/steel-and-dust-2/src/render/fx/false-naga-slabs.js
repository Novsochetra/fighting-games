import { FX_COLORS } from '../../art/fx-colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { SLAB_DROPS, slabTilt } from '../../sim/hazards/false-naga-slab.js';
import { slabTiltUp } from '../../sim/hazards/false-naga-slab-back.js';
import { STROKES } from './false-naga-drone.js';
import { drawFxFrame } from './fx-sheets.js';
import { drawTilted } from './tilted.js';

const WATER = { over: 20, wide: 80, tall: 200 };
// two drones bear it, one at each end, their tails out of step: [aside of its middle, ticks later]
const CARRIERS = [
  [-28, 7],
  [28, 0],
];
// how far under the slab they fly, how far each stroke of their tails heaves it, when both are clear of the
// paving's top and pass before its broken end, and when the water it falls in has closed over them
const DRONES = { under: 2, heave: [0, 1, 0, -1], clear: 38, gone: SLAB_DROPS + 3 };
// the freed water brings one back in the saddle of a swell, which sinks again once the slab is down: how
// far under a slab's place the pool lies, and what of the swell stands over it
const SWELL = { pool: 24, saddle: 2, lands: 45, sinks: 4, half: 34 };
// what runs off its low edge: a bead gathers there, lets go, and falls apart
const DRIPS = [-12, -3, 5, 11];
const DRIP = { every: 30, apart: 11, hangs: 9, falls: 0.16, breaks: 11 };

const fallAt = ({ direction, fall, wide }, aside) => Math.round((fall * aside * direction) / wide);

function drawCarriers(painter, sheets, slab) {
  if (slab.time >= DRONES.gone) {
    return;
  }

  const { ticks } = FX_SPRITES.falseNagaDrone;
  for (const [aside, late] of CARRIERS) {
    const beat = Math.floor((slab.time + late) / ticks) % STROKES;
    const at = aside * slab.direction;
    drawFxFrame(painter, sheets, {
      name: 'falseNagaDrone',
      frame: beat,
      x: slab.x + at,
      y: slab.y + DRONES.under + DRONES.heave[beat] + fallAt(slab, at),
      facing: slab.direction,
    });
  }
}

function drawSwellUnder(painter, sheets, { place, time, x, y }) {
  const { frames, ticks } = FX_SPRITES.falseNagaSwell;
  const pool = place.y + SWELL.pool;
  const { context } = painter;
  context.save();
  context.beginPath();
  context.rect(x - SWELL.half, 0, SWELL.half * 2, pool);
  context.clip();
  drawFxFrame(painter, sheets, {
    name: 'falseNagaSwell',
    frame: Math.floor(time / ticks) % frames,
    x,
    y: y - SWELL.saddle + Math.max(0, time - SWELL.lands) * SWELL.sinks,
  });
  context.restore();
}

function drawDrips(painter, { x, y, direction, fall, wide, time }) {
  DRIPS.forEach((aside, i) => {
    const age = (time + i * DRIP.apart) % DRIP.every;
    const fallen = Math.max(0, age - DRIP.hangs);
    const at = {
      x: x + aside,
      y: y + fallAt({ direction, fall, wide }, aside) + DRIP.falls * fallen ** 2,
    };
    painter.alpha(1).use(FX_COLORS.jadeFoam);
    if (fallen < DRIP.breaks) {
      painter.rect(at.x, Math.round(at.y), 1, 1 + Math.min(1, age >> 2));
    } else {
      painter.alpha(0.7).rect(at.x - 1, Math.round(at.y), 1, 1);
      painter.rect(at.x + 1, Math.round(at.y) - 2, 1, 1);
    }
  });
  painter.alpha(1);
}

// the paving hides the drones till they have the slab over its end, and the water takes all of it in
function clipToWay(context, { from, direction, time }) {
  const paving = from.y + 16;
  if (time >= DRONES.clear) {
    context.beginPath();
    context.rect(from.x - WATER.wide, 0, WATER.wide * 2, paving + WATER.over);
    context.clip();

    return;
  }

  const end = from.x + direction * 14;
  const before = direction > 0 ? end - WATER.wide : end;
  const past = direction > 0 ? end : end - WATER.wide;
  context.beginPath();
  context.rect(before, paving - WATER.tall, WATER.wide, WATER.tall);
  context.rect(past, 0, WATER.wide, paving + WATER.over);
  context.clip();
}

const pictureOf = (backdrop, { art }) => {
  const deck = backdrop?.tiles?.decks?.[art];

  return deck?.ready ? deck.image : null;
};

// a slab on the backs of two drones, off the paving and into the pool; or, `comes`, the freed water
// brings it up again by itself
export function drawFalseNagaSlab(painter, slab, sheets, { backdrop } = {}) {
  const image = pictureOf(backdrop, slab);
  if (!image) {
    return;
  }

  const { x, y, direction, time, comes } = slab;
  const fall = comes ? slabTiltUp(time) : slabTilt(time);
  const foot = { x: Math.round(x), y: Math.round(y) + image.height };
  const under = { ...foot, direction, fall, wide: image.width, time };
  const { context } = painter;
  context.save();
  if (comes) {
    drawSwellUnder(painter, sheets, { ...slab, ...foot });
  } else {
    clipToWay(context, slab);
    drawCarriers(painter, sheets, under);
  }

  drawTilted(context, { image, x: under.x, y: Math.round(y), direction, fall });
  drawDrips(painter, under);
  context.restore();
}

// where a slab stood its bed came up with it: the paving's end is broken out, and the pool runs off it
export function drawSocket(painter, { x, y, direction, time }, sheets) {
  const { frames, ticks } = FX_SPRITES.isleBreach;
  const beats = frames / 2;
  const frame = (Math.floor(time / ticks) % beats) + (direction > 0 ? beats : 0);
  drawFxFrame(painter, sheets, { name: 'isleBreach', frame, x: Math.round(x), y });
}
