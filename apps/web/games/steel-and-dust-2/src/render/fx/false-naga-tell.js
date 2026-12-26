import { FX_COLORS } from '../../art/fx-colors.js';
import { hashInt } from '../../lib/math.js';
import { drawFxFrame } from './fx-sheets.js';

// what lies on the stones before the water stands up there, by the ticks still to come: they grow wet,
// they boil, and the first of it is up
const LOOKS = { throws: 8, boils: 20 };
const HOPS = { count: 4, wide: 20, lasts: 11, high: 7 };

function lookAt(left) {
  if (left <= LOOKS.throws) {
    return { frame: 4, facing: 1 };
  }

  return left <= LOOKS.boils
    ? { frame: 2 + ((left >> 2) & 1), facing: 1 }
    : { frame: 1, facing: (left >> 3) & 1 ? 1 : -1 };
}

export function drawGrit(painter, { x, y, tick }) {
  painter.use(FX_COLORS.footDust);
  for (let i = 0; i < HOPS.count; i++) {
    const beat = tick + i * 4;
    const share = (beat % HOPS.lasts) / HOPS.lasts;
    const aside = hashInt(i * 23 + Math.floor(beat / HOPS.lasts) * 61) % HOPS.wide;
    const up = Math.round(4 * HOPS.high * share * (1 - share));
    painter.rect(Math.round(x) - HOPS.wide / 2 + aside, y - 1 - up, 1, 1);
  }
}

export function drawPuddle(painter, sheets, { x, y, facing = 1 }) {
  drawFxFrame(painter, sheets, {
    name: 'falseNagaPuddle',
    frame: 0,
    x: Math.round(x),
    y: y + 2,
    facing,
  });
}

// `time` runs up to 0, when the blow is there. High and dry on a slab no water lies: its grit hops from the
// first, and only what boils is seen
export function drawTell(painter, sheets, { x, y, time, isDry = false }) {
  const left = -time;
  if (!isDry && left <= LOOKS.boils + 8) {
    drawPuddle(painter, sheets, { x, y });
  }

  const at = { x: Math.round(x), y: y + 1 };
  const isBoiling = left <= LOOKS.boils;
  if (!isDry || isBoiling) {
    drawFxFrame(painter, sheets, { name: 'falseNagaTell', ...lookAt(left), ...at });
  }

  if (isDry || isBoiling) {
    drawGrit(painter, { x, y, tick: time + 600 });
  }
}
