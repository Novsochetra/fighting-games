import { CLEAR_WATER_COLORS } from '../../../art/clear-water-colors.js';
import { clamp } from '../../../lib/math.js';
import { drawFx } from './fx-sprite.js';
import { wrapX } from './motion.js';
import { drawBody, filledShare, floorsUnder, openSpans } from './np-refill-water.js';
import { playingFrame } from './playing-frame.js';

// the shares of its way up between which the gush gives out
const GUSH = [0.4, 0.62];
// the painted spout, from a thread to a flood, and its end, by its ticks: it dies down to the mouth's own
// pour even while the water is held back for a hero still in the pool
const SPOUT = { swells: 40, gives: 300, gone: 340, beat: 9 };
const [THREAD, SWOLLEN, FLOOD, ENDING] = [0, 1, 2, 3];
const begun = new WeakMap();
const FOAM = { every: 19, life: 74, calm: 5 };
const ROLL = { reach: 26, tall: 4 };

export function foamPiece(i, { tick, span, share }) {
  if (share >= 1 && i % FOAM.calm) {
    return null;
  }

  const local = wrapX(tick + i * 31, FOAM.life);
  const wide = Math.round((2 + (i % 4)) * Math.sin((Math.PI * local) / FOAM.life));
  const drifted = i * FOAM.every + Math.floor(tick / 9) * (i % 2 ? 1 : -1);
  const x = span.from + wrapX(drifted, Math.max(1, span.to - span.from));

  return wide > 1 && x + wide <= span.to ? { x, wide } : null;
}

function drawFoam(painter, { spans, row, share }, tick) {
  for (const span of spans) {
    for (let i = 0; i * FOAM.every < span.to - span.from; i++) {
      const piece = foamPiece(i, { tick, span, share });
      if (piece) {
        painter.use(CLEAR_WATER_COLORS.foamBody).rect(piece.x, row, piece.wide, 2);
        painter.use(CLEAR_WATER_COLORS.foamLight).rect(piece.x, row, piece.wide - 1, 1);
      }
    }
  }
}

function drawRoll(painter, { spans, row, x }, { tick, force }) {
  for (let i = -ROLL.reach; i < ROLL.reach; i += 2) {
    const spot = x + i;
    const near = 1 - Math.abs(i) / ROLL.reach;
    const tall = Math.round(near * ROLL.tall * force * (0.7 + 0.3 * Math.sin(tick / 4 + i)));
    if (tall > 0 && spans.some(({ from, to }) => spot >= from && spot + 2 <= to)) {
      painter.use(CLEAR_WATER_COLORS.foamBody).rect(spot, row - tall, 2, tall + 1);
      painter.use(CLEAR_WATER_COLORS.foamLight).rect(spot, row - tall, 2, 1);
    }
  }
}

export function spoutFrame(age, share) {
  if (age >= SPOUT.gone || share >= GUSH[1]) {
    return null;
  }

  if (age >= SPOUT.gives || share >= GUSH[0]) {
    return ENDING;
  }

  if (age < SPOUT.swells) {
    return age < SPOUT.swells / 2 ? THREAD : SWOLLEN;
  }

  return age % (SPOUT.beat * 2) < SPOUT.beat ? FLOOD : SWOLLEN;
}

function ageOf(basin, tick) {
  if (!begun.has(basin)) {
    begun.set(basin, tick);
  }

  return tick - begun.get(basin);
}

function drawSpout(painter, { effect, water, frame }, air) {
  const name = effect.spout[frame];
  const image = air.sprites?.[name]?.image;
  if (image) {
    const [, y] = effect.mouth;
    const shown = clamp((water.row + 1 - y) / image.height, 0, 1);
    drawFx(painter, air.sprites, name, { x: water.mouth, y, shown, blend: 'source-over' });
  }
}

function drawBurst(painter, { effect, water }, air) {
  const name = playingFrame(effect.burst, air.tick);
  const image = air.sprites?.[name]?.image;
  if (image) {
    const box = { x: water.x - (image.width >> 1), y: water.row + 2 - image.height };
    drawFx(painter, air.sprites, name, { ...box, blend: 'source-over' });
  }
}

function drawGush(painter, { effect, water, age }, air) {
  const frame = spoutFrame(age, water.share);
  if (frame === null) {
    return;
  }

  drawSpout(painter, { effect, water, frame }, air);
  drawRoll(painter, water, { tick: air.tick, force: frame === FLOOD ? 1 : 0.5 });
  if (frame === SWOLLEN || frame === FLOOD) {
    drawBurst(painter, { effect, water }, air);
  }
}

// a pool let out by the raiders comes back (`pool`, an offset in it): it bursts from the holy mouth
// over it, brown with the silt it stirs, and clears to the garden's jade as it rises
export function drawNpRefill(painter, air) {
  const { effect, game, zoneLeft = 0 } = air;
  const inPool = zoneLeft + effect.pool;
  const basin = game?.terrain?.floods?.find(
    ({ basin: isBasin, from, to }) => isBasin && inPool >= from && inPool < to,
  );
  const share = basin ? filledShare(basin) : null;
  if (share === null) {
    begun.delete(basin);

    return;
  }

  const { cameraX } = air;
  const row = Math.round(basin.level);
  const shift = Math.round(zoneLeft + cameraX);
  const open = openSpans(game.terrain, basin, row);
  const [spans, floors] = [open, floorsUnder(game.terrain, open)].map((stretches) =>
    stretches.map((one) => ({ ...one, from: one.from - shift, to: one.to - shift })),
  );
  const water = {
    spans,
    floors,
    row,
    share,
    bed: basin.bed,
    mouth: Math.round(effect.mouth[0] - cameraX),
    x: Math.round(effect.lands - cameraX),
  };

  const { tick } = air;
  drawBody(painter.context, water);
  drawFoam(painter, water, tick);
  drawGush(painter, { effect, water, age: ageOf(basin, tick) }, air);
}
