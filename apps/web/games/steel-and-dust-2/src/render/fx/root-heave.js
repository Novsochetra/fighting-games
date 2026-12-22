import { FX_COLORS } from '../../art/fx-colors.js';
import { GUARDIAN_MOVES } from '../../data/enemies/moves/guardian-moves.js';
import { easeOutCubic } from '../../lib/math.js';
import { crackPath, openCrack } from './crack-path.js';
import { PIXEL, fineLine, flicker, snap } from './fine-pixels.js';
import { isBlinking } from './mark-blink.js';

// the mark is laid this long before the root bursts; the paving splits over most of it
const MARK_TICKS = GUARDIAN_MOVES.figRoots.roots.underHero;
const OPEN_TICKS = 30;
const OPEN_REACH = 18;
// the slabs either side of the split lift as the root comes up under them: [ahead, long, most]
const SLABS = [
  [-9, 7, 2.5],
  [3, 6, 3],
];
const GRITS = 5;
const GRIT_LIFE = 10;
const PUFFS = 3;

const sinceMarked = (root) => MARK_TICKS + root.time;
const at = (root, part) => ({ x: root.x + part.x, y: root.y + part.y });

function drawSplit(context, root, segments) {
  for (const segment of segments) {
    const from = at(root, segment.from);
    const to = at(root, segment.to);
    context.fillStyle = FX_COLORS.rootCrack;
    fineLine(context, { from, to, width: segment.start < 4 ? 2 : 1 });

    context.fillStyle = FX_COLORS.heaveLip;
    const lip = (point) => ({ x: point.x + PIXEL, y: point.y - PIXEL });
    fineLine(context, { from: lip(from), to: lip(to), width: 1 });
  }
}

function drawSlab(context, root, [ahead, long, most], share) {
  const lift = snap(most * share);
  const x = snap(root.x + ahead);
  const top = snap(root.y - lift);

  context.fillStyle = FX_COLORS.rootCrack;
  context.fillRect(x, top + PIXEL * 2, long, lift);
  context.fillStyle = FX_COLORS.heaveSlab;
  context.fillRect(x, top, long, PIXEL * 2);
  context.fillStyle = FX_COLORS.heaveLip;
  context.fillRect(x, top, long - PIXEL * 2, PIXEL);
}

function drawGrit(context, root, share) {
  const since = sinceMarked(root);
  for (let i = 0; i < GRITS; i++) {
    const life = (since + (i * GRIT_LIFE) / GRITS) % GRIT_LIFE;
    const side = flicker(Math.round(root.x) + i, Math.floor(since / GRIT_LIFE)) < 0.5 ? -1 : 1;
    const x = root.x + side * (1 + life * 0.5);
    const y = root.y - 1 - life * (GRIT_LIFE - life) * 0.1 * share;
    context.fillStyle = i % 2 ? FX_COLORS.stoneSkin : FX_COLORS.heaveSlab;
    context.fillRect(snap(x), snap(y), PIXEL, PIXEL);
  }
}

function drawDust(context, root, share) {
  const since = sinceMarked(root);
  context.fillStyle = FX_COLORS.heaveDust;
  for (let i = 0; i < PUFFS; i++) {
    context.globalAlpha = 0.35 * share * flicker(Math.round(root.x) + i * 7, since >> 2);
    const x = snap(root.x + (i - 1) * 5);
    context.fillRect(x, snap(root.y - 2 - i), PIXEL * 4, PIXEL * 2);
  }

  context.globalAlpha = 1;
}

export function drawRootHeave(context, root) {
  const share = easeOutCubic(Math.min(1, Math.max(0, sinceMarked(root)) / OPEN_TICKS));
  SLABS.forEach((slab) => drawSlab(context, root, slab, share));

  const segments = openCrack(crackPath(Math.round(root.x)), 2 + OPEN_REACH * share);
  drawSplit(context, root, segments);
  if (isBlinking(root.time)) {
    context.fillStyle = FX_COLORS.heaveWarn;
    context.fillRect(snap(root.x - 2), snap(root.y - PIXEL), PIXEL * 9, PIXEL);
  }

  drawGrit(context, root, share);
  drawDust(context, root, share);
}
