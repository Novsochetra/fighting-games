import { COLORS } from '../../../art/colors.js';
import { FX_COLORS } from '../../../art/fx-colors.js';
import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { BREATH, CLAP, PALM, SWEEP } from '../../../data/enemies/hive-titan-beats.js';
import { BITE_HALF } from '../../../sim/bosses/hive-titan/breath.js';
import { shareOf } from '../../../sim/bosses/hive-titan/duel.js';
import { PIXEL, ellipseRows, fillRows, fineRect } from '../../fx/fine-pixels.js';

const TALL = 5;
const PALM_HALF = 21;
const HAND_HALF = 20;
const CHEVRONS_EVERY = 14;
const CHEVRON_STEP = 2;

// in the game's own red, as every danger is
function bar(painter, { from, to, floor, share, tick }) {
  const { context } = painter;
  painter.alpha(0.42 + 0.5 * share * ((tick >> 2) & 1 ? 1 : 0.5));
  context.fillStyle = COLORS.red;
  fineRect(context, { x: from, y: floor - 0.5, width: to - from, height: TALL });
  context.fillStyle = FX_COLORS.dangerLight;
  fineRect(context, { x: from, y: floor - 0.5, width: to - from, height: 1 });
  painter.alpha(1);
}

const CHEVRON_ROWS = 8;
const CHEVRON_WIDE = 3;

function chevron(context, { x, top, direction }) {
  for (let i = 0; i < CHEVRON_ROWS; i++) {
    const tip = Math.min(i, CHEVRON_ROWS - 1 - i) * direction;
    const left = x + (tip + (direction < 0 ? -CHEVRON_WIDE : 0)) * PIXEL;
    fineRect(context, { x: left, y: top + i * PIXEL, width: CHEVRON_WIDE * PIXEL, height: PIXEL });
  }
}

function drawRunningArrows(painter, { from, to, floor, tick }) {
  const direction = Math.sign(to - from);
  const count = Math.max(1, Math.floor(Math.abs(to - from) / CHEVRONS_EVERY));
  const lead = Math.floor(tick / CHEVRON_STEP) % count;
  painter.context.fillStyle = HIVE_TITAN_COLORS.arrow;
  for (let i = 0; i < count; i++) {
    const behind = (lead - i + count) % count;
    painter.alpha(behind < 4 ? 1 - behind * 0.18 : 0.38);
    const x = from + direction * (i + 0.5) * CHEVRONS_EVERY;
    chevron(painter.context, { x, top: floor + 0.5, direction });
  }

  painter.alpha(1);
}

function palmSign(painter, act, { floor, tick }) {
  if (act.age >= PALM.land || act.x === undefined) {
    return;
  }

  const share = shareOf(act, 0, PALM.fall);
  painter.alpha(0.3 + 0.4 * share);
  painter.context.fillStyle = HIVE_TITAN_COLORS.shade;
  const rows = ellipseRows(PALM_HALF * (0.55 + 0.45 * share), 2);
  fillRows(painter.context, { x: act.x, y: floor - 1, rows });

  const ends = { from: act.x - PALM_HALF, to: act.x + PALM_HALF };
  bar(painter, { ...ends, floor, share, tick });
}

function sweepSign(painter, act, { floor, tick }) {
  if (act.from === undefined || act.age >= SWEEP.rush) {
    return;
  }

  const lane = act.from < act.to ? [-HAND_HALF, HAND_HALF] : [HAND_HALF, -HAND_HALF];
  const [from, to] = [act.from + lane[0], act.to + lane[1]];
  const share = shareOf(act, 0, SWEEP.rush);
  bar(painter, { from: Math.min(from, to), to: Math.max(from, to), floor, share, tick });
  drawRunningArrows(painter, { from: act.from, to: act.to, floor, tick });
}

function clapSign(painter, act, { floor, tick, left, right }) {
  if (act.age >= CLAP.meet || act.x === undefined) {
    return;
  }

  const share = shareOf(act, 0, CLAP.rush);
  bar(painter, { from: left, to: right, floor, share: share * 0.4, tick });
  bar(painter, { from: act.x - HAND_HALF, to: act.x + HAND_HALF, floor, share, tick });
  if (act.age < CLAP.rush) {
    drawRunningArrows(painter, { from: left, to: act.x - HAND_HALF, floor, tick });
    drawRunningArrows(painter, { from: right, to: act.x + HAND_HALF, floor, tick });
  }
}

function biteSign(painter, act, { floor, tick, face }) {
  if (act.age < BREATH.low || act.age >= BREATH.bite) {
    return;
  }

  const share = shareOf(act, BREATH.low, BREATH.bite);
  bar(painter, { from: face.x - BITE_HALF, to: face.x + BITE_HALF, floor, share, tick });
}

const SIGNS = { palm: palmSign, sweep: sweepSign, clap: clapSign, breath: biteSign };

export function drawSigns(painter, duel) {
  const place = { ...duel, tick: duel.time };
  for (const act of duel.acts.filter(({ age, over }) => age > 0 && age < over)) {
    SIGNS[act.kind]?.(painter, act, place);
  }
}
