import { LAKE_COLORS } from '../../art/lake-colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';
import { VIEW_WIDTH } from '../../config.js';
import { BOAT_DECK_Y, LAKE } from '../../data/boats.js';
import { BOMB, DRIFT_LOG, GYRO } from '../../data/lake-hazards.js';
import { isConvoy } from '../../sim/hazards/boat-motion.js';
import { logBob } from '../../sim/hazards/drift-logs.js';
import { floorUnderBomb } from '../../sim/hazards/gyro-bombs.js';
import { drawLakeFrame } from './lake-sprites.js';

const FIRE_FADE = 20;
// foam and spray are thin water over the hulls: they must not read as solid white
const WAKE_ALPHA = 0.4;
const SPRAY_ALPHA = 0.8;
// the spray's crest curls ahead of the stem: it is drawn turned round, this far back from it
const SPRAY_BACK = 30;
// the log's own painted width, wider than the reach it strikes with
const LOG_HALF = 45;
const WARN_ROWS = 40;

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
    drawLakeFrame(context, sheets, {
      name: 'fire',
      frame,
      x: fire.deck.x + fire.dx,
      y: fire.deck.y,
    });
  }

  context.globalAlpha = 1;
}

// the decks are dark wood at night, so the bomb's mark is a red glow round its shadow, growing
// as the bomb falls and blinking once it is close
function drawShadow(painter, { bomb, floor, tick }) {
  const closeness = Math.min(1, Math.max(0, 1 - (floor - bomb.y) / (floor - GYRO.y)));
  const half = Math.round(4 + 10 * closeness);
  const blink = floor - bomb.y < WARN_ROWS && (tick >> 2) & 1;

  painter.alpha(blink ? 0.85 : 0.3 + 0.4 * closeness);
  painter.use(FX_COLORS.telegraph).rect(bomb.x - half, floor - 2, half * 2, 3);
  painter.use(FX_COLORS.dangerLight).rect(bomb.x - half + 2, floor - 3, half * 2 - 4, 1);
  painter.alpha(0.6);
  painter.use(LAKE_COLORS.bombShadow).rect(bomb.x - half / 2, floor - 2, half, 2);
  painter.alpha(1);
}

function drawShadows(painter, { game, raid }) {
  for (const bomb of raid.bombs) {
    const floor = floorUnderBomb(game, bomb);
    if (!bomb.batted && floor < LAKE.level) {
      drawShadow(painter, { bomb, floor, tick: game.tickCount });
    }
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
  drawShadows(painter, { game, raid });
}
