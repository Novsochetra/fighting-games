import { tileHash } from '../tiles/tile-cells.js';

const COLUMN = 110;
const MOTES = 7;
const RING_PERIOD = 70;
const BOB_PERIOD = 40;
const PUFF_TICKS = 20;
const ARROW_ROWS = 9;
const PUFFS = 3;
const HOP_TICKS = 50;
const HALO_HEIGHT = 56;

// a warm column of light stands over the deck, brightest at its foot, breathing slowly
function drawColumn(painter, { x, width, floor, tick, colors }) {
  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'lighter';

  const breath = 0.75 + 0.25 * Math.sin(tick / 22);
  for (let band = 0; band < 6; band++) {
    const height = Math.round((COLUMN * (6 - band)) / 6);
    painter
      .alpha(0.05 * breath)
      .use(colors.glow)
      .rect(x + 4, floor - height, width - 8, height);
  }

  painter
    .alpha(0.12 * breath)
    .use(colors.core)
    .rect(x + 12, floor - 40, width - 24, 40);

  context.restore();
  painter.alpha(1);
}

// motes rise through the column, each on its own beat, so the light looks alive
function drawMotes(painter, { x, width, floor, tick, colors }) {
  painter.use(colors.mote);
  for (let i = 0; i < MOTES; i++) {
    const rise = (tick * 0.6 + i * 37) % COLUMN;
    const drift = Math.round(Math.sin((tick + i * 50) / 18) * 3);
    const moteX = x + 6 + ((i * 23) % Math.max(1, width - 12)) + drift;
    painter.alpha(1 - rise / COLUMN).rect(moteX, Math.round(floor - 4 - rise), 1, 1);
  }

  painter.alpha(1);
}

// a ring of light spreads over the deck and fades, again and again
function drawRing(painter, { x, width, floor, tick, colors }) {
  const phase = (tick % RING_PERIOD) / RING_PERIOD;
  const half = Math.round((width / 2) * (0.4 + 0.6 * phase));
  const middle = Math.round(x + width / 2);

  painter.alpha(1 - phase).use(colors.ring);
  painter.rect(middle - half, floor - 1, half * 2, 1);
  painter.rect(middle - half + 3, floor - 2, half * 2 - 6, 1);
  painter.alpha(1);
}

// an arrow bobs over the deck and points down at it, outlined dark, its gold breathing
function drawArrow(painter, { x, width, floor, tick, colors }) {
  const middle = Math.round(x + width / 2);
  const bob = Math.round(Math.sin((tick / BOB_PERIOD) * Math.PI * 2) * 3);
  const top = floor - 74 + bob;
  for (let row = 0; row < ARROW_ROWS; row++) {
    const half = ARROW_ROWS - row;
    painter.use(colors.arrowEdge).rect(middle - half - 1, top + row, half * 2 + 2, 1);
    painter.use(colors.arrow).rect(middle - half + 1, top + row, Math.max(0, half * 2 - 2), 1);
  }

  painter.use(colors.arrowEdge).rect(middle - 1, top + ARROW_ROWS, 2, 1);
  painter.use(colors.arrowEdge).rect(middle - 4, top - 6, 8, 6);
  painter.use(colors.arrow).rect(middle - 3, top - 6, 6, 5);

  const glow = 0.25 + 0.25 * Math.sin((tick / 30) * Math.PI * 2);
  painter
    .alpha(glow)
    .use(colors.core)
    .rect(middle - 5, top - 7, 10, ARROW_ROWS + 8);
  painter.alpha(1);
}

function drawPuff(painter, { x, width, floor, tick, colors }, index) {
  const joints = Math.max(1, Math.floor(width / 16));
  const beat = tick + index * 7;
  const joint = tileHash(Math.floor(beat / PUFF_TICKS) + index * 31, joints) % joints;
  const age = beat % PUFF_TICKS;
  const puffX = x + 16 * (joint + 1) - (joint + 1 === joints ? 8 : 0);

  painter.alpha(0.9 * (1 - age / PUFF_TICKS)).use(colors.dust);
  painter.rect(puffX - 2, floor - 2 - Math.round(age * 0.6), 3, 2);
  painter.rect(puffX + 1, floor - 4 - Math.round(age * 0.4), 2, 2);
  painter.rect(puffX - 3, floor - 3 - Math.round(age * 0.3), 2, 1);
  painter.alpha(1);
}

// a floor about to give breathes dust out of its joints, now one, now another, and now and then
// a pebble hops on it
function drawDust(painter, spot) {
  for (let index = 0; index < PUFFS; index++) {
    drawPuff(painter, spot, index);
  }

  const { x, width, floor, tick, colors } = spot;
  const hop = tick % HOP_TICKS;
  if (hop < 12) {
    const hopX = x + (tileHash(Math.floor(tick / HOP_TICKS), 7) % Math.max(1, width - 4)) + 2;
    painter.use(colors.crack).rect(hopX, floor - 1 - Math.round(hop * (12 - hop) * 0.12), 2, 2);
  }
}

function drawHalo(painter, { x, width, floor, tick, halo }) {
  if (!halo?.ready) {
    return;
  }

  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'lighter';
  context.globalAlpha = 0.55 + 0.2 * Math.sin(tick / 22);
  const [glowWidth, glowHeight] = [width + 24, HALO_HEIGHT];
  context.drawImage(halo.image, x - 12, floor - glowHeight + 8, glowWidth, glowHeight);
  context.restore();
}

// the cue that a cleared zone's lift waits for the heroes (`light`, a column of light, or `halo`,
// a soft round glow), or its floor is about to give (`dust`)
export function drawExitCue(painter, spot) {
  if (spot.style === 'dust') {
    drawDust(painter, spot);
  } else {
    if (spot.style === 'halo') {
      drawHalo(painter, spot);
    } else {
      drawColumn(painter, spot);
    }

    drawMotes(painter, spot);
    drawRing(painter, spot);
  }

  drawArrow(painter, spot);
}
