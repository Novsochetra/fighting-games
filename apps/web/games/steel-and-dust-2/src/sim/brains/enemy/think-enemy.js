import { screenEdges } from '../../fighters/arena-bounds.js';
import { takeToken } from '../../fighters/tokens.js';
import { playRise } from '../../bosses/rising.js';
import { turnTo } from '../../bosses/wading.js';
import { holdPost } from '../../hazards/posts.js';
import { isFightOver } from '../../stage/loot-time.js';
import { tryBlink } from './blink.js';
import { thinkBoss } from './boss.js';
import { tryLeap } from './leap.js';
import { goesAboard } from './left-behind.js';
import { thinkMelee } from './melee.js';
import { standStill, walk } from './movement.js';
import { paceIn } from './outrun.js';
import { takeOwnWay } from './own-ways.js';
import { keepsPost } from '../../stage/posts.js';
import { riseFromWater } from '../../stage/surfacing.js';
import { thinkSlinger } from './slinger.js';
import { overStakes } from './stakes.js';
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
  walk(fighter, 1, paceIn(game, fighter));
  if (!overStakes(game, fighter)) {
    tryLeap(game, fighter, middle);
  }
}

function standsAtPost(game, fighter) {
  if (!keepsPost(game, fighter)) {
    return false;
  }

  standStill(fighter);

  return true;
}

function stillComingIn(game, fighter) {
  if (riseFromWater(fighter)) {
    if (fighter.def.wades) {
      playRise(game, fighter);
    }

    return true;
  }

  if (fighter.entering) {
    walkIntoArena(game, fighter);
    return true;
  }

  return holdPost(game, fighter) || goesAboard(game, fighter) || standsAtPost(game, fighter);
}

function fightIsOff(game) {
  return allHeroesDown(game) || game.mode !== 'play' || isFightOver(game);
}

function isPlayerDown(player) {
  return player.state === 'down' || player.state === 'getup';
}

function faceThePlayer(game, fighter) {
  const dx = heroNear(game, fighter.x).x - fighter.x;
  if (fighter.def.turns) {
    turnTo(fighter, dx);
  } else if (!fighter.def.floats) {
    // one who floats turns her head in her own time (bosses/ap-turning.js)
    fighter.facing = dx >= 0 ? 1 : -1;
  }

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
  if (fightIsOff(game) || fighter.turning > 0) {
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

  if (takeOwnWay(game, fighter, { distance, playerDown })) {
    return;
  }

  thinkRaider(game, fighter, { distance, playerDown });
}
