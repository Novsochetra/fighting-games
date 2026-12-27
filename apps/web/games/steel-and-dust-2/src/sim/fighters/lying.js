import { clamp } from '../../lib/math.js';
import { addDust } from '../fx/particles.js';
import { missionOf } from '../stage/mission.js';
import { roomFor } from './lying-room.js';
import { nudge } from './terrain-motion.js';

const LYING = new Set(['down', 'ko']);
// how quick he rolls to where he will lie: ever slower, as one who slides to a stop
const ROLL = { most: 3, share: 0.25, least: 0.75 };
// one with no floor for him anywhere near goes up once more, and is gone at the top of it
const LAST_HOP = { vy: -2.8, blinksFrom: 32, puff: 9, over: 8 };
const RECOVERS = 24;

// a beaten one may still be steered as he bounces off the floor he first fell on
const lies = ({ state, airborne, koBounced, endsAloft, def }) =>
  LYING.has(state) && !def?.boss && (!airborne || state === 'down' || koBounced || endsAloft);

function rollTo(terrain, body, x) {
  const way = x - body.x;
  const quick = clamp(Math.abs(way) * ROLL.share, ROLL.least, ROLL.most);

  body.vx = 0;
  nudge(terrain, body, Math.sign(way) * Math.min(Math.abs(way), quick));
}

function goAloft(game, body) {
  if (!body.endsAloft) {
    Object.assign(body, { endsAloft: true, airborne: true, vx: 0, vy: LAST_HOP.vy });
    body.stateTime = LAST_HOP.blinksFrom;
  }

  body.stateTime++;
  if (body.vy >= 0) {
    body.removed = true;
    addDust(game, { x: body.x, y: body.y - LAST_HOP.over, count: LAST_HOP.puff });
  }
}

// nowhere to lie: one beaten is gone out of the air, and one who is not finds his feet
function settleWithoutRoom(game, body) {
  if (body.side !== 'enemy') {
    return;
  }

  if (body.state === 'ko') {
    goAloft(game, body);
  } else if (!body.airborne) {
    Object.assign(body, { state: 'hurt', stateTime: RECOVERS, vx: 0 });
  }
}

// the feet find a floor for a whole body, so one that falls at a deck's end lies half in the air: where the mission says
// how far it may stick out (`bodyOverhang`), it rolls to where there is room for all of it
export function settleBodies(game) {
  const { bodyOverhang } = missionOf(game);
  if (bodyOverhang === undefined) {
    return;
  }

  for (const body of game.fighters.filter(lies)) {
    const room = body.endsAloft ? null : roomFor(game, body, bodyOverhang);
    if (!room) {
      settleWithoutRoom(game, body);
    } else if (room.x !== body.x) {
      rollTo(game.terrain, body, room.x);
    }
  }
}
