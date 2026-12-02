import { VIEW_WIDTH } from '../../config.js';
import { BOAT_DECK_Y } from '../../data/boats.js';
import { DRIFT_LOG } from '../../data/lake-hazards.js';
import { applyHit } from '../combat/apply-hit.js';
import { jump } from '../fighters/actions.js';
import { hazardAttacker } from './hazard-attacker.js';
import { isRaider, throwOverboard } from './overboard.js';

export function launchDriftLog(game) {
  const x = game.camera.x + VIEW_WIDTH + DRIFT_LOG.halfWidth + 30;

  game.lakeRaid.logs.push({ x, y: BOAT_DECK_Y, time: 0, struck: [] });
  game.io.sfx('splash', false, { x });
}

function inItsWay(log, fighter) {
  return (
    !fighter.removed &&
    fighter.state !== 'ko' &&
    fighter.state !== 'ult' &&
    !fighter.entering &&
    fighter.y > log.y - DRIFT_LOG.height &&
    fighter.y <= log.y + 1 &&
    Math.abs(fighter.x - log.x) <= DRIFT_LOG.halfWidth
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

function seesItComing(log, raider) {
  const ahead = raider.x - (log.x - DRIFT_LOG.halfWidth);

  return (
    isRaider(raider) &&
    ON_FOOT.has(raider.state) &&
    !raider.airborne &&
    !raider.entering &&
    Math.abs(raider.y - log.y) <= 8 &&
    ahead <= 0 &&
    ahead >= -DRIFT_LOG.hopAhead
  );
}

function drift(game, log) {
  log.x += DRIFT_LOG.speed;
  log.time++;

  for (const fighter of game.fighters) {
    if (!log.struck.includes(fighter) && inItsWay(log, fighter)) {
      strike(game, log, fighter);
    } else if (seesItComing(log, fighter)) {
      const vx = -Math.sign(DRIFT_LOG.speed) * DRIFT_LOG.hopSpeed;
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
