import { AP_HEIGHT, AP_SWOOP, AP_THORNS } from '../../data/ap.js';
import { activeEnd } from '../../data/moves/define-move.js';
import { clamp } from '../../lib/math.js';
import { isBroken } from '../hazards/fences.js';
import { flyAt, holdStill } from './ap-flight.js';
import { marksOf, pathY, swoopPath } from './ap-path.js';
import { swoopRoom } from './ap-places.js';
import { catchOnThorns } from './ap-thorns.js';
import { facePrey } from './ap-turning.js';

const DRAWS_BACK = 0.5;

const isStanding = (fence) => Boolean(fence) && !isBroken(fence);

// a little like a wave, as far as the picture has room for it
function drawBack(game, boss, pace) {
  const { min, max } = swoopRoom(game);
  const to = clamp(boss.x - boss.facing * pace, min, max);
  boss.vx = clamp(to - boss.x, -pace, pace);
}

// she follows her prey till the last moment, drawing back
function aim(game, boss, move, time) {
  const { ai } = boss;
  const { recoils } = AP_SWOOP;
  if (time < move.startup - AP_SWOOP.lock || !ai.swoop) {
    const prey = facePrey(game, boss);
    ai.swoop = swoopPath(game, boss, prey);
    ai.swoop.marks = marksOf(game, ai.swoop);
    drawBack(game, boss, DRAWS_BACK);
  } else if (time >= move.startup - recoils.ticks) {
    drawBack(game, boss, recoils.by / recoils.ticks);
  }

  ai.swoop.isSet = time >= move.startup - AP_SWOOP.lock;
}

function dive(game, boss) {
  holdStill(boss);
  const { swoop } = boss.ai;
  swoop.from = { x: boss.x, y: boss.y };
  swoop.speed = AP_SWOOP.speed[0];
  game.io.sfx('apSwoop', false, { x: boss.x, dir: boss.facing });
}

const reaches = (path, x, goal) => (x - goal) * path.direction >= 0;

function climbOut(boss, move) {
  boss.moveTime = activeEnd(move) - 1;
  boss.vx = boss.facing * AP_SWOOP.speed[0];
  flyAt(boss, AP_HEIGHT.drift);
}

function fly(game, boss, move) {
  const { swoop } = boss.ai;
  swoop.speed = Math.min(AP_SWOOP.speed[1], swoop.speed + AP_SWOOP.gain);
  boss.x += swoop.direction * swoop.speed;
  const y = pathY(game, swoop, boss.x);
  // how steep her way down is, which the streak of light behind her lies along
  swoop.falls = (y - boss.y) / swoop.speed;
  boss.y = y;

  const { caughtBy, direction } = swoop;
  if (isStanding(caughtBy) && reaches(swoop, boss.x, caughtBy.x - direction * AP_THORNS.off)) {
    catchOnThorns(game, boss, caughtBy);
  } else if (reaches(swoop, boss.x, swoop.end)) {
    climbOut(boss, move);
  }
}

export function playSwoop(game, boss, move, time) {
  if (time === 0) {
    boss.ai.swoop = null;
    flyAt(boss, AP_HEIGHT.swoop);
    game.io.sfx('apBreath', false, { x: boss.x });
  }

  if (time < move.startup) {
    aim(game, boss, move, time);
  } else if (time < activeEnd(move)) {
    if (time === move.startup) {
      dive(game, boss);
    }

    fly(game, boss, move);
  }
}
