import { screenEdges } from '../../fighters/arena-bounds.js';
import { playFalseNagaRise } from '../../bosses/false-naga-rise.js';
import { playRise } from '../../bosses/rising.js';
import { turnTo } from '../../bosses/wading.js';
import { holdPost } from '../../hazards/posts.js';
import { isFightOver } from '../../stage/loot-time.js';
import { tryBlink } from './blink.js';
import { paceEntry, standBraced } from './braced.js';
import { thinkBoss } from './boss.js';
import { stepIn } from './brink.js';
import { thinkDrummer } from './drummer.js';
import { stopAtFace } from './face-stop.js';
import { keepUp } from './keep-up.js';
import { comeOutLast } from './last-one.js';
import { tryLeap } from './leap.js';
import { goesAboard } from './left-behind.js';
import { makesRoom } from './make-room.js';
import { thinkMelee } from './melee.js';
import { standStill, walk } from './movement.js';
import { paceIn } from './outrun.js';
import { takeOwnWay } from './own-ways.js';
import { keepsPost } from '../../stage/posts.js';
import { riseFromWater } from '../../stage/surfacing.js';
import { waitsOutside } from './one-by-one.js';
import { thinkSlinger } from './slinger.js';
import { overStakes } from './stakes.js';
import { thinkThief } from './thief.js';
import { passTurnOn } from './pass-turn.js';
import { thinkTurn } from './turns.js';
import { allHeroesDown, heroNear } from '../../coop/heroes.js';
import { isLanding } from '../../shield-frames.js';

function arenaMiddle(game) {
  const { left, right } = screenEdges(game);

  return (left + right) / 2;
}

// the camera can run on ahead of a raider still walking in, so it may meet a moat on the way
function walkIntoArena(game, fighter) {
  keepUp(game, fighter);
  const middle = arenaMiddle(game);

  fighter.facing = middle >= fighter.x ? 1 : -1;
  if (waitsOutside(game, fighter)) {
    standStill(fighter);
    return;
  }

  walk(fighter, 1, paceIn(game, fighter) * paceEntry(game, fighter));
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
  // one held in a pose rides his raft or gathers himself for a leap (sim/gallop/boarders.js)
  if (fighter.posed) {
    standStill(fighter);

    return true;
  }

  if (riseFromWater(fighter)) {
    if (fighter.def.wades) {
      (fighter.def.inPools ? playFalseNagaRise : playRise)(game, fighter);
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
    fighter.ai.cooldown -= fighter.quickened > 0 ? 2 : 1;
  }

  return Math.abs(dx);
}

function brainOf({ drums, ranged }) {
  if (drums) {
    return thinkDrummer;
  }

  return ranged ? thinkSlinger : thinkMelee;
}

function thinkRaider(game, fighter, situation) {
  if (fighter.def.thief && thinkThief(game, fighter)) {
    return;
  }

  const think = brainOf(fighter.def);
  think(game, fighter, situation);
}

function goAbout(game, fighter, situation) {
  if (makesRoom(game, fighter)) {
    return;
  }

  if (!takeOwnWay(game, fighter, situation)) {
    thinkRaider(game, fighter, situation);
    stopAtFace(game, fighter);
  }

  stepIn(game, fighter);
}

export function thinkEnemy(game, fighter) {
  if (fighter.state !== 'idle' && fighter.state !== 'walk') {
    return;
  }

  if (stillComingIn(game, fighter)) {
    return;
  }

  const distance = faceThePlayer(game, fighter);
  if (fightIsOff(game) || fighter.turning > 0 || isLanding(fighter)) {
    standStill(fighter);
    return;
  }

  if (fighter.def.boss) {
    thinkBoss(game, fighter, distance);
    return;
  }

  if (standBraced(game, fighter, distance)) {
    return;
  }

  fightOn(game, fighter, distance);
}

function fightOn(game, fighter, distance) {
  const playerDown = isPlayerDown(heroNear(game, fighter.x));
  comeOutLast(game, fighter, playerDown);
  passTurnOn(game, fighter);
  thinkTurn(game, fighter, { distance, playerDown });
  if (fighter.def.blink && tryBlink(game, fighter, distance)) {
    return;
  }

  goAbout(game, fighter, { distance, playerDown });
}
