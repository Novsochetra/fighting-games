import { VIEW_WIDTH } from '../../config.js';
import { BOAT_DECK_Y } from '../../data/boats.js';
import { DRIFT_LOG } from '../../data/lake-hazards.js';
import { applyHit } from '../combat/apply-hit.js';
import { jump } from '../fighters/actions.js';
import { airBoatUnder } from './air-boats.js';
import { hazardAttacker } from './hazard-attacker.js';
import { waterAt } from '../stage/terrain.js';
import { isRaider, throwOverboard } from './overboard.js';

// what comes down the lake: a log, or in a flood whatever it has carried off, each of its pictures
// (`sheet`, `frames`) in turn
const artOf = ({ sheet, frames }, count) =>
  sheet ? { art: { name: sheet, frame: frames[count % frames.length] } } : {};

export function launchDriftLog(game, { flotsam = {}, count = 0 } = {}) {
  const x = game.camera.x + VIEW_WIDTH + DRIFT_LOG.halfWidth + 30;
  // with the far landing on screen it would come floating through its deck
  if (flotsam.sheet && !waterAt(game.terrain, x)?.lake) {
    return;
  }

  game.lakeRaid.logs.push({ x, y: BOAT_DECK_Y, time: 0, struck: [], ...artOf(flotsam, count) });
  game.io.sfx('splash', false, { x });
}

export function inItsWay(log, fighter, { height, halfWidth } = DRIFT_LOG) {
  return (
    !fighter.removed &&
    fighter.state !== 'ko' &&
    fighter.state !== 'ult' &&
    !fighter.entering &&
    fighter.y > log.y - height &&
    fighter.y <= log.y + 1 &&
    Math.abs(fighter.x - log.x) <= halfWidth
  );
}

function strike(game, log, fighter) {
  const direction = Math.sign(DRIFT_LOG.speed);
  log.struck.push(fighter);

  if (isRaider(fighter)) {
    throwOverboard(game, fighter, { direction, bonus: DRIFT_LOG.sweepBonus });
    return;
  }

  if (fighter.side === 'player') {
    const attacker = hazardAttacker({ x: log.x, direction, side: 'enemy' }, 'none');
    applyHit(game, {
      attacker,
      target: fighter,
      move: DRIFT_LOG.hero,
      x: fighter.x,
      y: fighter.y - 10,
    });
  }
}

const ON_FOOT = new Set(['idle', 'walk', 'run']);

export function seesItComing(log, raider, { halfWidth, hopAhead } = DRIFT_LOG) {
  const ahead = raider.x - (log.x - halfWidth);

  return (
    isRaider(raider) &&
    ON_FOOT.has(raider.state) &&
    !raider.airborne &&
    !raider.entering &&
    Math.abs(raider.y - log.y) <= 8 &&
    ahead <= 0 &&
    ahead >= -hopAhead
  );
}

function drift(game, log) {
  log.x += DRIFT_LOG.speed;
  log.time++;

  for (const fighter of game.fighters) {
    if (!log.struck.includes(fighter) && inItsWay(log, fighter)) {
      strike(game, log, fighter);
    } else if (seesItComing(log, fighter)) {
      // a boat that takes him along in the air meets the log for him, and a hop on would end past its prow
      const speed = airBoatUnder(game, fighter) ? 0 : DRIFT_LOG.hopSpeed;
      const vx = -Math.sign(DRIFT_LOG.speed) * speed;
      jump(game, fighter, { vy: DRIFT_LOG.hopVy, vx });
    }
  }
}

export function updateDriftLogs(game) {
  const raid = game.lakeRaid;
  for (const log of raid.logs) {
    drift(game, log);
  }

  raid.logs = raid.logs.filter((log) => log.x > game.camera.x - DRIFT_LOG.halfWidth - 60);
}

export const logBob = (log) => Math.round(Math.sin(log.time * DRIFT_LOG.bobRate) * DRIFT_LOG.bob);
