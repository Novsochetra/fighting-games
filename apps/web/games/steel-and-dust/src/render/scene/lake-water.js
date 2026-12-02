import { VIEW_WIDTH } from '../../config.js';
import { BOAT_DECK_Y, LAKE } from '../../data/boats.js';
import { BOMB, DRIFT_LOG } from '../../data/lake-hazards.js';
import { isConvoy } from '../../sim/hazards/boat-motion.js';
import { logBob } from '../../sim/hazards/drift-logs.js';
import { drawBombMarks } from './bomb-marks.js';
import { drawLakeFrame } from './lake-sprites.js';

const FIRE_FADE = 20;
// foam and spray are thin water over the hulls: they must not read as solid white
const WAKE_ALPHA = 0.4;
const SPRAY_ALPHA = 0.8;
// the spray's crest curls ahead of the stem: it is drawn turned round, this far back from it
const SPRAY_BACK = 30;
// the log's own painted width, wider than the reach it strikes with
const LOG_HALF = 45;

const onScreen = (x, cameraX, margin) => x > cameraX - margin && x < cameraX + VIEW_WIDTH + margin;

function drawLogs(context, sheets, { raid, cameraX, tick }) {
  for (const log of raid.logs) {
    if (onScreen(log.x, cameraX, DRIFT_LOG.halfWidth + 20)) {
      const y = log.y + 6 + logBob(log);
      drawLakeFrame(context, sheets, { name: 'log', x: log.x, y });

      const lead = log.x - LOG_HALF + SPRAY_BACK + ((tick >> 3) & 1);
      context.globalAlpha = SPRAY_ALPHA;
      drawLakeFrame(context, sheets, { name: 'spray', x: lead, y: LAKE.swell + 3 });
      context.globalAlpha = 1;
    }
  }
}

function drawWakes(context, sheets, { boats, cameraX, tick }) {
  for (const boat of boats) {
    const moving = isConvoy(boat)
      ? boat.sailing && boat.x < boat.mooring
      : !['docked', 'sinking'].includes(boat.state);
    if (moving && onScreen(boat.x + boat.width / 2, cameraX, boat.width)) {
      const facing = boat.side > 0 ? -1 : 1;
      const bow = facing > 0 ? boat.x + boat.width + 14 : boat.x - 14;
      const stern = facing > 0 ? boat.x - 6 : boat.x + boat.width + 6;
      const flicker = (tick >> 3) & 1;
      const waterline = LAKE.swell + 1 - (BOAT_DECK_Y - boat.y);

      context.globalAlpha = WAKE_ALPHA;
      drawLakeFrame(context, sheets, { name: 'wake', x: stern, y: waterline + flicker, facing });
      context.globalAlpha = SPRAY_ALPHA;
      const spray = { name: 'spray', x: bow - SPRAY_BACK * facing + flicker, y: waterline - 2 };
      drawLakeFrame(context, sheets, { ...spray, facing: -facing });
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
  drawWakes(painter.context, sheets, { boats: game.boats, cameraX, tick });
  drawRings(painter.context, sheets, raid);
  drawLogs(painter.context, sheets, { raid, cameraX, tick });
  drawFires(painter.context, sheets, { raid, tick });
  drawBombMarks(painter, { game, raid, sheets });
  drawSpouts(painter.context, sheets, raid);
}
