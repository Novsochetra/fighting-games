import { screenEdges } from '../../fighters/arena-bounds.js';
import { takeToken } from '../../fighters/tokens.js';
import { isFightOver } from '../../stage/loot-time.js';
import { tryBlink } from './blink.js';
import { thinkBoss } from './boss.js';
import { tryClimb } from './climb.js';
import { tryLeap } from './leap.js';
import { thinkMelee } from './melee.js';
import { standStill, walk } from './movement.js';
import { riseFromWater } from '../../stage/surfacing.js';
import { thinkSlinger } from './slinger.js';
import { thinkThief } from './thief.js';
import { allHeroesDown, heroNear } from '../../coop/heroes.js';

function arenaMiddle(game) {
  const { left, right } = screenEdges(game);

  return (left + right) / 2;
}

// the camera can run on ahead of a raider still walking in, so it may meet a moat on the way
function walkIntoArena(game, fighter) {
  const middle = arenaMiddle(game);

  fighter.facing = middle >= fighter.x ? 1 : -1;
  walk(fighter, 1, 1);
  tryLeap(game, fighter, middle);
}

function stillComingIn(game, fighter) {
  if (riseFromWater(fighter)) {
    return true;
  }

  if (fighter.entering) {
    walkIntoArena(game, fighter);
    return true;
  }

  return false;
}

function fightIsOff(game) {
  return allHeroesDown(game) || game.mode !== 'play' || isFightOver(game);
}

function isPlayerDown(player) {
  return player.state === 'down' || player.state === 'getup';
}

function faceThePlayer(game, fighter) {
  const dx = heroNear(game, fighter.x).x - fighter.x;
  fighter.facing = dx >= 0 ? 1 : -1;
  if (fighter.ai.cooldown > 0) {
    fighter.ai.cooldown--;
  }

  return Math.abs(dx);
}

function maybeTakeToken(game, fighter, playerDown) {
  if (!fighter.hasToken && fighter.ai.cooldown <= 0 && !playerDown && Math.random() < 0.03) {
    takeToken(game, fighter);
  }
}

function thinkRaider(game, fighter, situation) {
  if (fighter.def.thief && thinkThief(game, fighter)) {
    return;
  }

  const think = fighter.def.ranged ? thinkSlinger : thinkMelee;
  think(game, fighter, situation);
}

export function thinkEnemy(game, fighter) {
  if (fighter.state !== 'idle' && fighter.state !== 'walk') {
    return;
  }

  if (stillComingIn(game, fighter)) {
    return;
  }

  const distance = faceThePlayer(game, fighter);
  if (fightIsOff(game)) {
    standStill(fighter);
    return;
  }

  if (fighter.def.boss) {
    thinkBoss(game, fighter, distance);
    return;
  }

  const playerDown = isPlayerDown(heroNear(game, fighter.x));
  maybeTakeToken(game, fighter, playerDown);
  if (fighter.def.blink && tryBlink(game, fighter, distance)) {
    return;
  }

  if (tryClimb(game, fighter)) {
    return;
  }

  thinkRaider(game, fighter, { distance, playerDown });
}
