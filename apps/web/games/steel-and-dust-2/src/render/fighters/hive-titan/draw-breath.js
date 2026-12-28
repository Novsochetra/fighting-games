import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { BREATH } from '../../../data/enemies/hive-titan-beats.js';
import { shareOf } from '../../../sim/bosses/hive-titan/duel.js';
import { fineLine, fineRect, flicker } from '../../fx/fine-pixels.js';
import { drawLeaf } from './leaf.js';

const STREAKS = 40;
const STREAK_PARTS = 6;
const STREAK_LONG = 0.15;
const LEAVES = 22;
const MOUTH_UP = 33;
const REACH = 200;
const TALL = 92;

function pathAt({ seed, turn, side, mouth }, share) {
  const away = REACH * (0.35 + 0.65 * flicker(seed, turn));
  const high = TALL * flicker(seed + 40, turn) ** 1.4;
  const near = share ** 1.7;
  const dips = Math.sin(near * Math.PI) * high * 0.35;

  return {
    x: mouth.x + side * away * (1 - near),
    y: mouth.floor - 3 - high * (1 - near) + dips * 0.5 - (MOUTH_UP - 3) * near,
  };
}

function flowOf(seed, { time, mouth, period }) {
  const at = time / period + flicker(seed, 1);
  const turn = Math.floor(at);
  const side = flicker(seed + 90, turn) < 0.5 ? -1 : 1;

  return { turn, share: at - turn, path: { seed, turn, side, mouth } };
}

// in screen pixels
const thickOf = (part, share) => Math.max(1, Math.round((3 - part * 0.8) * (0.5 + share * 0.7)));

function drawStreak(context, { path, share }) {
  for (let i = 0; i < STREAK_PARTS; i++) {
    const [before, after] = [i + 1, i].map((step) =>
      pathAt(path, Math.max(0, share - (step / STREAK_PARTS) * STREAK_LONG)),
    );
    fineLine(context, { from: before, to: after, width: thickOf(i, share) });
  }
}

function drawStreaks(painter, flow) {
  for (let i = 0; i < STREAKS; i++) {
    const { share, path } = flowOf(i * 7 + 3, { ...flow, period: 30 });
    painter.alpha(Math.min(1, share * 3) * flow.strength * (i % 3 === 2 ? 0.55 : 0.9));
    painter.context.fillStyle = HIVE_TITAN_COLORS.breath[i % 3];
    drawStreak(painter.context, { path, share });
  }
}

function drawLeaves(painter, flow) {
  painter.alpha(flow.strength);
  for (let i = 0; i < LEAVES; i++) {
    const { share, turn, path } = flowOf(i * 13 + 200, { ...flow, period: 56 });
    drawLeaf(painter.context, {
      ...pathAt(path, share),
      turns: Math.floor(flow.time / (share > 0.5 ? 2 : 4)) + i,
      tone: (i + turn) % 3,
    });
  }
}

const BANDS = [
  { rise: 0.12, wide: 0.07, long: 46, gap: 26 },
  { rise: 0.26, wide: 0.08, long: 60, gap: 40 },
  { rise: 0.41, wide: 0.07, long: 52, gap: 44 },
  { rise: 0.56, wide: 0.06, long: 40, gap: 50 },
];
const BAND_STEP = 2;
const BAND_SPEED = 3.4;

function drawBand(context, { rise, wide, long, gap }, { mouth, time, side, late }) {
  for (let away = 24; away < REACH + 20; away += BAND_STEP) {
    const along = (away + time * BAND_SPEED + late) % (long + gap);
    if (along < long) {
      const ends = Math.min(1, along / 14, (long - along) / 14);
      const thick = away * wide * ends;
      const y = mouth.floor - 12 - away * rise * (0.55 + away / (REACH * 2.2));
      fineRect(context, {
        x: mouth.x + side * away - (side < 0 ? BAND_STEP : 0),
        y: y - thick / 2,
        width: BAND_STEP,
        height: thick,
      });
    }
  }
}

function drawWind(painter, flow) {
  const { context } = painter;
  context.fillStyle = HIVE_TITAN_COLORS.breath[0];
  for (const [i, band] of BANDS.entries()) {
    painter.alpha((0.24 - i * 0.03) * flow.strength);
    for (const side of [-1, 1]) {
      drawBand(context, band, { ...flow, side, late: i * 37 + (side > 0 ? 21 : 0) });
    }
  }
}

export function drawBreath(painter, { acts, face, floor, time }) {
  const act = acts.find(({ kind }) => kind === 'breath');
  if (!act || act.age < BREATH.low || act.age >= BREATH.bite) {
    return;
  }

  const strength = shareOf(act, BREATH.low, BREATH.pull);
  const flow = { time, strength, mouth: { x: face.x, floor } };
  drawWind(painter, flow);
  drawStreaks(painter, flow);
  drawLeaves(painter, flow);
  painter.alpha(1);
}
