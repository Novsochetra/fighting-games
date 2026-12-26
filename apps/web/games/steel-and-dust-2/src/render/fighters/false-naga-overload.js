import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../config.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { hashInt } from '../../lib/math.js';
import { dryFloors } from '../../sim/hazards/false-naga-columns.js';
import { drawColumnMark, drawFalseNagaColumn } from '../fx/false-naga-column.js';

// it draws the light out of noon while it overloads, and each colour stays its own under it
const DIM = 0.94;
const EASES = 24;
const MARGIN = 8;
// a dry slab lies in the light this far over its top and under it, and the dusk comes back to it in
// steps at both its ends
const SLAB = { over: 3, under: 9 };
const ENDS = [2, 2];
// sparks that rise out of the gaps of its plates
const EMBERS = { count: 9, lasts: 46, wide: 52, foot: 128, high: 1.7 };

function strengthOf({ move, moveTime }) {
  return Math.max(0, Math.min(1, moveTime / EASES, (activeEnd(move) - moveTime) / EASES));
}

// a slab from end to end in upright bands, with how much of the light each has
function bandsOf({ left, right, lit }) {
  const [outer, inner] = ENDS;
  const [first, second] = [left + outer, left + outer + inner];
  const [last, beforeLast] = [right - outer, right - outer - inner];

  return [
    [left, first, lit / 3],
    [first, second, (lit * 2) / 3],
    [second, beforeLast, lit],
    [beforeLast, last, (lit * 2) / 3],
    [last, right, lit / 3],
  ];
}

function shade(painter, strength, [left, top, right, foot]) {
  painter.alpha(DIM * strength).rect(left, top, right - left, foot - top);
}

function shadeFloor(painter, strength, { from, to, left, right, row, stretches }) {
  const [top, foot] = [row - SLAB.over, row + SLAB.under];
  shade(painter, strength, [from, -MARGIN, to, top]);
  shade(painter, strength, [from, top, left, foot]);
  shade(painter, strength, [right, top, to, foot]);
  shade(painter, strength, [from, foot, to, VIEW_HEIGHT + MARGIN]);
  for (const [start, end, lit] of stretches.flatMap(bandsOf)) {
    shade(painter, strength * (1 - lit), [start, top, end, foot]);
  }
}

function shadeRoad(painter, { game, fighter, cameraX }) {
  const strength = strengthOf(fighter);
  const [paving, bank] = dryFloors(game, fighter.move.columns, fighter.moveTime);
  const parts = [
    { ...paving, from: cameraX - MARGIN, to: bank.left },
    { ...bank, from: bank.left, to: cameraX + VIEW_WIDTH + MARGIN },
  ];
  painter.use(FX_COLORS.lakeDusk);
  parts.forEach((part) => shadeFloor(painter, strength, part));
}

function drawEmbers(painter, { x, strength }, tick) {
  for (let i = 0; i < EMBERS.count; i++) {
    const beat = tick + i * 11;
    const age = beat % EMBERS.lasts;
    const seed = hashInt(i * 29 + Math.floor(beat / EMBERS.lasts) * 61);
    const isHot = age < EMBERS.lasts / 2;
    painter.alpha(strength * Math.sin((age / EMBERS.lasts) * Math.PI));
    painter.use(isHot ? FX_COLORS.falseNagaSpark : FX_COLORS.falseNagaLight);
    const top = EMBERS.foot - (seed % 40) - Math.round(age * EMBERS.high);
    painter.rect(x - EMBERS.wide / 2 + (seed % EMBERS.wide), top, 1, 1);
  }

  painter.alpha(1);
}

const columnsOf = (game) => game.projectiles.filter(({ kind }) => kind === 'falseNagaColumn');

// `drawIt` puts it back over the dusk, as its light is the one that is left, and the marks where the
// water will stand up go over the dusk too, as clear as at noon
export function drawDusk(painter, scene, drawIt) {
  const { context } = painter;
  context.save();
  context.globalCompositeOperation = 'multiply';
  shadeRoad(painter, scene);
  context.restore();
  painter.alpha(1);

  const { game, view, fighter } = scene;
  drawColumnsBehind(painter, scene);
  drawIt();
  columnsOf(game).forEach((column) => drawColumnMark(painter, column, view.fxSheets));
  drawEmbers(painter, { x: Math.round(fighter.x), strength: strengthOf(fighter) }, game.tickCount);
}

// the columns beside it are drawn behind it, so that they do not hide it
export function drawColumnsBehind(painter, { game, view }) {
  for (const column of columnsOf(game)) {
    if (column.behind) {
      drawFalseNagaColumn(painter, column, view.fxSheets);
    }
  }
}
