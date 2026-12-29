import { SMOKE_CLOUD } from '../../../data/bat-stream.js';
import { streamShares } from '../../../sim/hazards/bat-stream.js';
import { shelters } from '../../../sim/hazards/fires.js';
import { drawCell } from './stream-art.js';

const FRAMES = 12;
const ROLL_TICKS = 5;
// the same three rows again, sunk to the dark
const SUNK_ROWS = 3;
const BY_FIRE = 0.35;
const LIGHT_EDGE = 28;
const BANDS = 4;

export function smokeCell({ time, ticks, seed }) {
  const { grow, fade } = SMOKE_CLOUD;
  if (time < grow) {
    return { row: 0, column: Math.floor((time / grow) * FRAMES) };
  }

  const left = ticks - time;
  if (left < fade) {
    return { row: 2, column: Math.min(FRAMES - 1, Math.floor((1 - left / fade) * FRAMES)) };
  }

  return { row: 1, column: Math.floor((time - grow + seed) / ROLL_TICKS) % FRAMES };
}

// how far a cloud lies out of every fire's round, 0 in one to 1 once it is well past its edge
function outOfLight(fires, { x }) {
  const past = fires.filter(shelters).map((fire) => Math.abs(x - fire.x) - fire.round);

  return Math.min(1, Math.max(0, Math.min(...past) / LIGHT_EDGE));
}

// how far a cloud has sunk into the dark of the stream: one by a fire keeps most of its light
export function smokeDark(game, cloud) {
  const { dark } = streamShares(game);

  return dark * (BY_FIRE + (1 - BY_FIRE) * outOfLight(game.fires, cloud));
}

// bent by the fan's stroke: band over band, each slid further than the one under it
function drawLeaning(context, sheet, { cell, column, row, x, y }, lean) {
  if (!sheet?.ready) {
    return;
  }

  const [width, height] = cell;
  const band = height / BANDS;

  for (let i = 0; i < BANDS; i++) {
    const shift = Math.round((lean * (BANDS - 1 - i)) / (BANDS - 1));
    const source = [column * width, row * height + i * band, width, band];
    context.drawImage(sheet.image, ...source, x + shift, y + i * band, width, band);
  }
}

function drawCloud(context, { sheet, smoke, dark }, cloud) {
  const { cell, foot } = smoke;
  const { row, column } = smokeCell(cloud);
  const place = {
    cell,
    column,
    x: Math.round(cloud.x - cell[0] / 2),
    y: Math.round(cloud.y) - foot + 2,
  };

  const draw = Math.round(cloud.lean ?? 0) ? drawLeaning : drawCell;

  if (dark < 1) {
    draw(context, sheet, { ...place, row }, cloud.lean);
  }

  if (dark > 0) {
    context.globalAlpha = dark;
    draw(context, sheet, { ...place, row: row + SUNK_ROWS }, cloud.lean);
    context.globalAlpha = 1;
  }
}

// over the fighters, so who stands in it is hidden; world space
export function drawSmokeClouds(painter, art, game) {
  if (!art) {
    return;
  }

  const { smoke } = art.spec;
  const sheet = art.sheets[smoke.sheet];
  for (const cloud of game.smokeClouds) {
    drawCloud(painter.context, { sheet, smoke, dark: smokeDark(game, cloud) }, cloud);
  }
}
