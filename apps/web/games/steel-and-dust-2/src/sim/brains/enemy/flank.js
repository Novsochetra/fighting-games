import { heroNear } from '../../coop/heroes.js';
import { jump } from '../../fighters/actions.js';
import { arenaBounds } from '../../fighters/arena-bounds.js';
import { onOneLevel } from '../../fighters/terrain-motion.js';
import { missionOf } from '../../stage/mission.js';
import { STEP_UP, faceAhead, floorBelow } from '../../stage/terrain.js';
import { HOP_WAIT, hopTimes, isResting, isWet } from './hop.js';
import { farOf, lineOf, sidesOf } from './line-order.js';

const RISES = -5.8;
// one who stands with his back to a wall or a ledge goes sooner, and from nearer
const HEMMED = { spare: -1, least: 10, every: 50 };

const isLight = ({ def }) => !def.ranged && !def.shield && Boolean(def.airStrip);

function landsAt(game, raider, { toX, side }) {
  const { terrain } = game;
  const { min, max } = arenaBounds(game, raider);
  const isLevel = Math.abs(floorBelow(terrain, toX, raider.y - STEP_UP) - raider.y) <= STEP_UP;

  return (
    toX > min &&
    toX < max &&
    isLevel &&
    !isWet(terrain, toX) &&
    faceAhead(terrain, raider, side, Math.abs(toX - raider.x)) === null
  );
}

function wantsOver(game, raider, { rule, hero }) {
  const { own, other } = sidesOf(game, raider);
  const far = farOf(raider, hero);
  const isHemmed = raider.ai.barred > 0;
  const { spare, least, every } = isHemmed ? HEMMED : { spare: 1, ...rule };

  return (
    own.length > other.length + spare &&
    own[0] !== raider &&
    far > least &&
    far < rule.from &&
    game.tickCount - (game.stage.flankedAt ?? -Infinity) > every
  );
}

const mayLeap = (game, raider, hero) =>
  Boolean(lineOf(game)) &&
  isLight(raider) &&
  !raider.hasToken &&
  !isResting(raider) &&
  !hero.airborne &&
  onOneLevel(game.terrain, raider, hero);

// where a road asks (`crew.flanks`) and far more of them stand on one side of the hero, a light one
// leaps over his head to the other: he only changes his place, and strikes nobody on the way
export function tryFlank(game, raider) {
  const rule = missionOf(game).crew?.flanks;
  const hero = heroNear(game, raider.x);
  if (!rule || !mayLeap(game, raider, hero) || !wantsOver(game, raider, { rule, hero })) {
    return false;
  }

  const side = Math.sign(hero.x - raider.x);
  const toX = hero.x + side * rule.lands;
  if (!landsAt(game, raider, { toX, side })) {
    return false;
  }

  jump(game, raider, { vy: RISES, vx: (toX - raider.x) / hopTimes(0).land });
  raider.ai.hopWait = HOP_WAIT;
  game.stage.flankedAt = game.tickCount;

  return true;
}
