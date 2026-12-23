import { RENDER_SCALE } from '../../config.js';
import { AP_COLORS } from '../../art/ap-colors.js';
import { chinOf } from '../../sim/bosses/ap-chin.js';
import { curveThrough, eased, spotsAlong } from '../fx/curves.js';
import { PIXEL, fineRect, flicker, inLight, snap } from '../fx/fine-pixels.js';
import { drawHalo } from '../fx/ghost-glow.js';

// how many screen pixels wide each light of a strand is, the faintest first
const inked = (widths, colors) => widths.map((width, i) => ({ width, color: colors[i] }));
const COLD = inked([7, 5, 3, 1], AP_COLORS.halo);
const WARM = inked([6, 4, 2], [AP_COLORS.warmRim, AP_COLORS.warm, AP_COLORS.warmHeart]);
const SECOND = inked([6, 4, 2], AP_COLORS.turned);
// it hangs in a slow wave, or below her hair it would be a ruled line, and drawn out behind her a quick one runs
// down it, wider and wider to its end: without that it would be a lance
const BENDS = { wide: 3.4, each: 0.62, pace: 0.05, from: 4 };
const RUNS = { wide: 4.2, each: 0.8, pace: 0.34, from: 10 };
// the second strand winds round the first, and close to it while they are drawn out, or they would beat about each
// other in corners
const WINDS = { wide: 5, each: 0.75, pace: 0.08, from: 3, drawn: 0.2 };
const CURVE = { eased: 6, steps: 6, gap: PIXEL };
const EDGE = 4;
// her face from the middle of it, and how far over the row of her chin her mouth begins
const FACE = { ahead: 5, half: 10, mouth: 2, over: 2.5 };
const TOUCH = { wide: 12, tall: 4, alpha: 0.9 };
const [SPARKS, SPARK_LIFE] = [4, 26];
// a strand is put together on a canvas of its own, one a view, so its light adds up nowhere where it bends
const sheets = new WeakMap();

// as wide as it is most of the way down, and its last links run out to a single pixel
const TIP = 4 / 12;
const widthAt = (width, share) => Math.max(1, Math.round(width * Math.min(1, (1 - share) / TIP)));

function overFloor(points, floor) {
  const under = points.findIndex(({ y }) => y >= floor);
  if (under < 1) {
    return { points, foot: null };
  }

  const [above, below] = [points[under - 1], points[under]];
  const share = (floor - above.y) / (below.y - above.y);
  const foot = { x: above.x + (below.x - above.x) * share, y: floor };

  return { points: [...points.slice(0, under), foot], foot };
}

// it does not go into the stone: there is a small bright round where it touches, and sparks run off that
function drawTouch(painter, foot, tick) {
  drawHalo(painter, { ...foot, ...TOUCH });
  painter.context.fillStyle = AP_COLORS.pale;
  for (let i = 0; i < SPARKS; i++) {
    const beat = tick + i * 7;
    const age = (beat % SPARK_LIFE) / SPARK_LIFE;
    const way = (flicker(i, Math.floor(beat / SPARK_LIFE)) - 0.5) * 26;
    painter.context.globalAlpha = 1 - age;
    fineRect(painter.context, {
      x: foot.x + way * age,
      y: foot.y - 1 - 9 * age * (1 - age),
      ...{ width: 1, height: 1 },
    });
  }

  painter.context.globalAlpha = 1;
}

function boxRound(spots) {
  const [across, down] = ['x', 'y'].map((side) => spots.map((spot) => spot[side]));
  const [left, top] = [across, down].map((values) => Math.floor(Math.min(...values)) - EDGE);
  const [right, foot] = [across, down].map((values) => Math.ceil(Math.max(...values)) + EDGE);

  return { left, top, width: right - left, height: foot - top };
}

function sheetFor(stamps, { left, top, width, height }) {
  const canvas = sheets.get(stamps) ?? stamps.createCanvas(1, 1);
  sheets.set(stamps, canvas);
  canvas.width = width * RENDER_SCALE;
  canvas.height = height * RENDER_SCALE;
  const context = canvas.getContext('2d');
  context.setTransform(RENDER_SCALE, 0, 0, RENDER_SCALE, -left * RENDER_SCALE, -top * RENDER_SCALE);

  return { canvas, context };
}

function layStrand(context, spots, { inks, part }) {
  for (const { width, color } of inks) {
    context.fillStyle = color;
    for (const { x, y, share } of spots) {
      const size = widthAt(width, share * part) * PIXEL;
      const [left, top] = [snap(x - size / 2), snap(y - size / 2)];
      context.fillRect(left, top, size, size);
    }
  }
}

// `part` is how much of the whole ribbon shows
function drawStrand(painter, points, { inks, part, strength }) {
  const spots = spotsAlong(curveThrough(points, CURVE.steps), { gap: CURVE.gap });
  if (strength <= 0 || !spots.length || !painter.stamps) {
    return;
  }

  const box = boxRound(spots);
  const { canvas, context } = sheetFor(painter.stamps, box);
  layStrand(context, spots, { inks, part });
  painter.context.globalAlpha = strength;
  inLight(painter.context, () =>
    painter.context.drawImage(canvas, box.left, box.top, box.width, box.height),
  );
  painter.context.globalAlpha = 1;
}

function waving(points, tick, { wide, each, pace, from }) {
  return points.map((point, i) => {
    const before = points[Math.max(0, i - 1)];
    const after = points[Math.min(points.length - 1, i + 1)];
    const long = Math.hypot(after.x - before.x, after.y - before.y) || 1;
    const out = Math.sin(i * each - tick * pace) * wide * Math.min(1, i / from);

    return {
      x: point.x - ((after.y - before.y) / long) * out,
      y: point.y + ((after.x - before.x) / long) * out,
    };
  });
}

const scaled = (wave, by) => ({ ...wave, wide: wave.wide * by });

// a strand that winds round the ribbon, the closer to it the further that is `drawn` out
export const woundRound = (points, tick, drawn = 0) =>
  waving(points, tick, scaled(WINDS, 1 - (1 - WINDS.drawn) * drawn));

// the line the ribbon is drawn along: its links with their corners taken off, and the waves that run down it
export function lineOf(boss, { links, tick, drawn = 0 }) {
  const hangs = [chinOf(boss), ...(boss.ribbon ?? []).slice(0, Math.round(links))];
  const hung = waving(eased(hangs, CURVE.eased), tick, scaled(BENDS, 1 - drawn));

  return waving(hung, tick, scaled(RUNS, drawn));
}

// before her mouth nothing may lie over the row of her chin, however her head is held, and behind that nothing over
// the middle of her face
function crossesFace({ x, y }, { boss, chin }) {
  const ahead = (x - boss.x) * boss.facing;
  const low = ahead > FACE.mouth ? chin.y - FACE.over : boss.y;

  return y < low && Math.abs(ahead - FACE.ahead) < FACE.half;
}

// coming down fast she leaves it over her, and it must not lie across her face then
export function isOverFace(boss, { links }) {
  const chin = chinOf(boss);

  return (boss.ribbon ?? [])
    .slice(0, Math.round(links))
    .some((link) => crossesFace(link, { boss, chin }));
}

export function drawRibbon(painter, boss, look) {
  const { tick, warm = 0, turned = 0, drawn = 0 } = look;
  const line = lineOf(boss, look);
  const { points, foot } = overFloor(line, boss.ribbonFloor);
  const part = points.length / line.length;
  drawStrand(painter, woundRound(points, tick, drawn), { part, inks: SECOND, strength: turned });
  drawStrand(painter, points, { part, inks: COLD, strength: 1 - warm });
  drawStrand(painter, points, { part, inks: WARM, strength: warm });
  if (foot) {
    drawTouch(painter, foot, tick);
  }
}
