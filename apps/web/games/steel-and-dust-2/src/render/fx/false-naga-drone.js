import { COLORS } from '../../art/colors.js';
import { FX_SPRITES } from '../../data/fx-sprites.js';
import { DRONE_TELL } from '../../sim/hazards/false-naga-drones.js';
import { hopAt, steepnessOf } from '../../sim/hazards/false-naga-drone-way.js';
import { drawGrit, drawPuddle } from './false-naga-tell.js';
import { drawFxFrame } from './fx-sheets.js';

export const STROKES = 4;
const LEAPS = { frame: 4, from: -0.5 };
const DIVES = { frame: 5, from: 0.42 };
// each of a string beats its tail a little later than the one before it
const LATER = 3;
const SHADOW = { half: 11, alpha: 0.3 };
// the places where they will skim the stones grow wet one after another, in the order they come
const NEXT_AFTER = 8;

function frameOf(drone) {
  const steep = steepnessOf(drone);
  if (steep < LEAPS.from) {
    return LEAPS.frame;
  }

  const stroke = Math.floor((drone.time + LATER * STROKES) / FX_SPRITES.falseNagaDrone.ticks);

  return steep > DIVES.from ? DIVES.frame : stroke % STROKES;
}

function drawShadow(painter, { x, y }) {
  painter.alpha(SHADOW.alpha).use(COLORS.outline);
  painter.rect(Math.round(x) - SHADOW.half, y, SHADOW.half * 2, 2);
  painter.alpha(1);
}

function clipToAir(context, drone) {
  const { from, to } = hopAt(drone);
  const water = [from, to].filter(({ isWater }) => isWater);
  const near = water.find(({ x }) => Math.abs(x - drone.x) < 24);
  context.beginPath();
  context.rect(Math.round(drone.x) - 40, 0, 80, Math.round(near ? near.row + 1 : drone.y + 40));
  context.clip();
}

function drawIt(painter, drone, sheets) {
  if (drone.time < 0) {
    return;
  }

  const { x, shadow } = drone;
  if (shadow !== null) {
    drawShadow(painter, { x, y: shadow });
  }

  const { y, direction } = drone;
  const at = { frame: frameOf(drone), x: Math.round(x), y: Math.round(y) - 6, facing: direction };
  painter.context.save();
  clipToAir(painter.context, drone);
  drawFxFrame(painter, sheets, { name: 'falseNagaDrone', ...at });
  painter.context.restore();
}

// they are of its own scales: while they cross it they fly behind its neck, so that they never lie on it
// as one lump (render/fighters/false-naga.js)
export function drawDrone(painter, drone, sheets) {
  if (!drone.crosses) {
    drawIt(painter, drone, sheets);
  }
}

export const drawDronesBehind = (painter, { game, view }) =>
  game.projectiles
    .filter(({ kind, crosses }) => kind === 'falseNagaDrone' && crosses)
    .forEach((drone) => drawIt(painter, drone, view.fxSheets));

// where one will touch: a puddle on the paving, and only grit that hops high and dry on a slab
function drawTouch(painter, sheets, { to, row, time, facing }) {
  const y = to.row ?? row;
  if (y < row) {
    drawGrit(painter, { x: to.x, y, tick: time + DRONE_TELL });
  } else {
    drawPuddle(painter, sheets, { x: to.x, y, facing });
  }
}

export function drawDroneMark(painter, { leads, time, hops, row }, sheets) {
  if (!leads || time < -DRONE_TELL) {
    return;
  }

  const since = time + DRONE_TELL;
  hops
    .filter(({ to }) => !to.isWater)
    .forEach(({ to, since: comesAt, ticks }, i) => {
      if (since >= i * NEXT_AFTER && time < comesAt + ticks) {
        drawTouch(painter, sheets, { to, row, time, facing: i % 2 ? -1 : 1 });
      }
    });
}
