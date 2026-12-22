import { LAKE_SPRITES } from '../../data/lake-sprites.js';
import { washOf } from '../../data/lake-washes.js';
import {
  SPRAY_ALPHA,
  boatsUnderWay,
  openWaterBetweenPiers,
  throwsSpray,
  wakePoints,
} from './boats-under-way.js';
import { drawLakeFrame } from './lake-sprites.js';

// the spray's crest curls ahead of the stem: it is drawn turned round, this far back from it
const SPRAY_BACK = 30;
// a spray thins out over this many pixels as it nears a pier's end, where a clip would cut it off
// in a straight line over open water
const SPRAY_FADE = 24;

function sprayOf(boat, tick) {
  const { facing, bow, flicker, waterline } = wakePoints(boat, tick);
  const x = bow - SPRAY_BACK * facing + flicker;
  const { frameWidth, anchorX } = LAKE_SPRITES.spray;
  const left = x - (facing > 0 ? frameWidth - 1 - anchorX : anchorX);

  return { x, y: waterline - 2, facing: -facing, left, right: left + frameWidth };
}

function sprayAlpha(spray, ends) {
  if (!ends) {
    return SPRAY_ALPHA;
  }

  const room = Math.min(spray.left - ends.from, ends.to - spray.right);

  return SPRAY_ALPHA * Math.max(0, Math.min(1, room / SPRAY_FADE));
}

// a lane's boats throw their spray as they are drawn: the raiders' far lane under the convoy's hulls,
// so a raider's spray never lies on a deck in front of it. A road with no boats under way draws
// nothing, not even a reset alpha
export function drawBowSprays(painter, { game, sheets, cameraX, raiders }) {
  const lane = (game.boats ?? []).filter((boat) => Boolean(boat.raiders) === raiders);
  const underWay = boatsUnderWay({ boats: lane, cameraX }).filter(throwsSpray);
  if (!underWay.length) {
    return;
  }

  const ends = openWaterBetweenPiers(game.terrain.water);
  const name = washOf(game.terrain.water).spray;
  const { context } = painter;
  for (const boat of underWay) {
    const spray = sprayOf(boat, game.tickCount);
    context.globalAlpha = sprayAlpha(spray, ends);
    drawLakeFrame(context, sheets, { name, ...spray });
  }

  context.globalAlpha = 1;
}
