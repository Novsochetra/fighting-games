import { COLORS } from '../../art/colors.js';
import { createFighter } from '../fighters/create-fighter.js';
import { placeOnGround } from '../fighters/terrain-motion.js';
import { createInput } from '../input/create-input.js';
import { addDust } from '../fx/particles.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { attachScarf } from '../pose/scarf.js';
import { isFightOver } from '../stage/loot-time.js';
import { reviveHero } from '../stage/revive.js';
import { groundAt } from '../stage/terrain.js';
import { heroesOf } from './heroes.js';

// the partner stands a step behind the player, and is out of reach a moment on stepping back on
const BEHIND = 26;
const ARRIVAL_GRACE = 90;

// a run for two names the second player's Shade and keeps one input for them across its roads
export function startCoop(game, heroId) {
  game.coop = { heroId, input: game.coop?.input ?? createInput() };
}

export function endCoop(game) {
  game.coop = null;
}

export function createPartner(game, terrain, x) {
  const partner = createFighter('player', 'player', x, groundAt(terrain, x));
  partner.facing = 1;
  partner.heroId = game.coop.heroId;
  partner.input = game.coop.input;
  attachScarf(partner);

  return partner;
}

export const partnerStart = (playerX) => playerX - BEHIND;

function puff(game, hero) {
  addDust(game, { x: hero.x, y: hero.y, count: 8, color: COLORS.sand });
}

// the world leaves out a fighter marked removed, so the partner is simply not there meanwhile
function stepOff(game, partner) {
  puff(game, partner);
  partner.away = true;
  partner.removed = true;
}

function stepOn(game, partner) {
  const { player } = game;
  partner.x = player.x - BEHIND * player.facing;
  placeOnGround(game.terrain, partner);
  Object.assign(partner, { away: false, removed: false, state: 'idle', stateTime: 0 });
  Object.assign(partner, { vx: 0, vy: 0, facing: player.facing, invincible: ARRIVAL_GRACE });
  attachScarf(partner);
  refreshPose(partner);
  game.fighters.push(partner);
  puff(game, partner);
}

function bringUp(game, hero) {
  const other = heroesOf(game).find((one) => one !== hero);
  Object.assign(hero, { leftBehind: false, x: other.x, y: other.y });
  attachScarf(hero);
}

// a hero who fell for good gets up again once the road's fight is won, to go on with the other
function wakeTheFallen(game) {
  for (const hero of heroesOf(game)) {
    if (hero.out) {
      hero.out = false;
      if (hero.leftBehind) {
        bringUp(game, hero);
      }

      reviveHero(game, hero);
    }
  }
}

// the way between two roads is the player's to run: the partner steps off as it starts and back
// on beside the player once it is over
export function keepPartnerOnRoad(game) {
  const { partner } = game;
  if (!partner) {
    return;
  }

  if (game.gateRun && !partner.away) {
    stepOff(game, partner);
  } else if (!game.gateRun && partner.away) {
    stepOn(game, partner);
  }

  if (isFightOver(game)) {
    wakeTheFallen(game);
  }
}
