import { VIEW_HEIGHT } from '../../config.js';
import { BOAT_KINDS, LAKE } from '../../data/boats.js';
import { BOMB, DRIFT_LOG } from '../../data/lake-hazards.js';
import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { washOf } from '../../data/lake-washes.js';
import { logBob } from '../../sim/hazards/drift-logs.js';
import { drawBombMarks } from './bomb-marks.js';
import {
  SPRAY_ALPHA,
  boatsUnderWay,
  boatsWithWakes,
  lakeUnderBoat,
  onScreen,
  openWaterOf,
  wakePoints,
} from './boats-under-way.js';
import { drawLakeFrame } from './lake-sprites.js';
import { drawRipples } from './raft-ripples.js';

const FIRE_FADE = 20;
// foam is thin water over the hulls: it must not read as solid white
const WAKE_ALPHA = 0.4;
// the spray's crest curls ahead of the log's end: it is drawn this far back from it
const SPRAY_BACK = 30;
// the log rides low, the swell over its lower rows, so it reads as in the water, not on it
const LOG_DRAUGHT = 10;

const LOG = { name: 'log', frame: 0 };

function drawLogs(context, sheets, { raid, cameraX, tick, spray }) {
  for (const log of raid.logs) {
    if (onScreen(log.x, cameraX, DRIFT_LOG.halfWidth + 20)) {
      const art = log.art ?? LOG;
      const y = log.y + LOG_DRAUGHT + logBob(log);
      drawLakeFrame(context, sheets, { ...art, x: log.x, y });

      // painted wider than the reach it strikes with
      const lead = log.x - LAKE_SPRITES[art.name].frameWidth / 2 + SPRAY_BACK + ((tick >> 3) & 1);
      context.globalAlpha = SPRAY_ALPHA;
      drawLakeFrame(context, sheets, { name: spray, x: lead, y: LAKE.swell + 3 });
      context.globalAlpha = 1;
    }
  }
}

function drawFires(context, sheets, { raid, tick }) {
  if (!raid.fires.length) {
    return;
  }

  for (const fire of raid.fires) {
    const left = BOMB.fireTicks - fire.time;
    context.globalAlpha = Math.min(1, left / FIRE_FADE);
    const frame = Math.floor((tick + fire.dx) / 5) % 4;
    // the painted frames barely move: turning it now and then makes the flames lick
    const facing = Math.floor((tick + fire.dx) / 7) % 2 ? -1 : 1;
    drawLakeFrame(context, sheets, {
      name: 'fire',
      frame,
      x: fire.deck.x + fire.dx,
      y: fire.deck.y,
      facing,
    });
  }

  context.globalAlpha = 1;
}

function drawSpouts(context, sheets, raid) {
  for (const spout of raid.spouts ?? []) {
    const frame = Math.min(5, Math.floor(spout.time / 6));
    drawLakeFrame(context, sheets, { name: 'waterBlast', frame, x: spout.x, y: LAKE.swell + 4 });
  }
}

function drawRings(context, sheets, raid) {
  if (!raid.rings.length) {
    return;
  }

  for (const ring of raid.rings) {
    context.globalAlpha = Math.max(0, 1 - ring.time / 40);
    drawLakeFrame(context, sheets, {
      name: 'rings',
      frame: Math.min(2, ring.time >> 3),
      x: ring.x,
      y: LAKE.swell,
    });
  }

  context.globalAlpha = 1;
}

// the other roads have no raid and no boats, and draw nothing here, not even a reset alpha
export function drawLakeWater(painter, { game, sheets, cameraX }) {
  const raid = game.lakeRaid;
  if (!raid || (!game.boats.length && !raid.logs.length && !raid.bombs.length)) {
    return;
  }

  const tick = game.tickCount;
  drawRings(painter.context, sheets, raid);
  const { spray } = washOf(game.terrain.water);
  drawLogs(painter.context, sheets, { raid, cameraX, tick, spray });
  drawFires(painter.context, sheets, { raid, tick });
  drawBombMarks(painter, { game, raid, sheets });
  drawSpouts(painter.context, sheets, raid);
}

function clipToLake(context, lake) {
  if (lake) {
    const { from, to } = openWaterOf(lake);
    context.beginPath();
    context.rect(from, 0, to - from, VIEW_HEIGHT);
    context.clip();
  }
}

function drawWakesOn(context, sheets, { lake, boats, tick, wash }) {
  context.save();
  clipToLake(context, lake);
  context.globalAlpha = wash.wakeAlpha ?? WAKE_ALPHA;
  for (const boat of boats) {
    const { facing, stern, flicker, waterline } = wakePoints(boat, tick);
    drawLakeFrame(context, sheets, { name: wash.wake, x: stern, y: waterline + flicker, facing });
  }

  context.restore();
}

// one hauled along so slowly that the water only opens behind it (`ripples` on its kind)
const ripples = ({ kind }) => Boolean(BOAT_KINDS[kind].ripples);

// under the boats, so the wake a boat trails runs under the hull behind it, not over its paint
export function drawWakes(painter, { game, sheets, cameraX }) {
  const { water } = game.terrain;
  const wakes = boatsWithWakes({ boats: game.boats, cameraX })
    .filter((boat) => !ripples(boat))
    .map((boat) => ({ boat, lake: lakeUnderBoat(water, boat) }));

  const scene = { tick: game.tickCount, wash: washOf(water) };
  for (const lake of new Set(wakes.map((wake) => wake.lake))) {
    const boats = wakes.filter((wake) => wake.lake === lake).map(({ boat }) => boat);
    drawWakesOn(painter.context, sheets, { lake, boats, ...scene });
  }
}

// on the open water itself, before the steps, the stems and the lamps that stand in it
export function drawStillWakes(painter, { game, cameraX }) {
  const tick = game.tickCount;
  for (const boat of boatsUnderWay({ boats: game.boats ?? [], cameraX }).filter(ripples)) {
    const { from } = lakeUnderBoat(game.terrain.water, boat);
    drawRipples(painter, { ...wakePoints(boat, tick), tick, from });
  }
}
