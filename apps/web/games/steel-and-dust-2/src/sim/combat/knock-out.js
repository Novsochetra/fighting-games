import { COLORS } from '../../art/colors.js';
import { restPair } from '../bosses/pair.js';
import { punch } from '../fx/camera-fx.js';
import { addFloatText, addRing, showBanner } from '../fx/effects.js';
import { buzz } from '../fx/haptics.js';
import { loseGear } from '../fx/kept-gear.js';
import { addSparks } from '../fx/particles.js';
import { startYielding } from '../bosses/yield.js';
import { takeRow } from '../fighters/hover.js';
import { releaseToken } from '../fighters/tokens.js';
import { holdLoot, holdsLoot } from '../items/held-loot.js';
import { dropLoot, lootOf } from '../items/loot-drops.js';
import { isMissionBoss } from '../stage/mission.js';
import { isFightOver, startLootTime } from '../stage/loot-time.js';
import { besideBody } from './beside-body.js';
import { startYieldingHome } from '../wall/going-home.js';
import { endCombo } from './combo.js';
import { shout } from './sounds.js';

function flashFall(game, enemy) {
  const y = enemy.y - 16 * enemy.scale;
  const count = enemy.def.boss ? 24 : 12;
  if (!enemy.def.rests) {
    shout(game, enemy, 'die');
  }

  addRing(game, { x: enemy.x, y, color: COLORS.gold, big: true });
  addSparks(game, { x: enemy.x, y, count, color: COLORS.gold, speed: 3.6 });
}

// the points and what he drops, or kept for a boss who holds them till he is stone (held-loot.js)
function payOut(game, enemy, points) {
  if (holdsLoot(game)) {
    holdLoot(game, { points, kinds: lootOf(game, enemy) });

    return;
  }

  addFloatText(game, {
    x: enemy.def.inPools ? besideBody(game, enemy) : enemy.x,
    y: enemy.y - 40 * enemy.scale,
    text: `+${points}`,
    color: COLORS.gold,
  });
  // one whose end is a story of its own leaves their loot in it
  if (!enemy.def.yields?.ends) {
    dropLoot(game, enemy);
  }
}

function slowIfLast(game) {
  const standing = game.fighters.filter(
    (fighter) => fighter.side === 'enemy' && fighter.state !== 'ko' && !fighter.posted,
  );
  if (standing.length === 0 && !game.stage.spawnQueue.length) {
    game.slowMotion = Math.max(game.slowMotion, 42);
  }
}

// one who yields is only stopped, and one who goes home as light is not killed: nothing bursts off them
function fall(game, enemy) {
  const { yields } = enemy.def;
  game.io.sfx(yields?.sound ?? 'ko', false, { x: enemy.x });
  if (yields) {
    startYielding(enemy);
  } else if (!enemy.def.goesHome) {
    flashFall(game, enemy);
  }
}

function knockOutEnemy(game, enemy, direction) {
  const boss = enemy.def.boss;
  const points = boss ? 5000 : 300;
  game.score += points;
  fall(game, enemy);
  punch(game, {
    x: enemy.x - game.camera.x,
    y: enemy.y - 16,
    time: boss ? 16 : 9,
    kickX: direction * 2,
    kickY: 0,
  });
  buzz(game, boss ? 'bossKnockOut' : 'knockOut');
  payOut(game, enemy, points);
  loseGear(game, { bearer: enemy, direction });
  slowIfLast(game);
  if (boss) {
    bossDown(game, enemy);
  }
}

// only the mission's own boss ends it; a mid-boss going down just opens the road
function bossDown(game, boss) {
  const endsMission = isMissionBoss(game, boss);
  if (boss === game.boss && endsMission && !isFightOver(game)) {
    startLootTime(game, boss);
  } else if (!endsMission) {
    showBanner(game, { text: `${boss.def.name} down`, color: COLORS.gold, time: 90 });
  }
}

function knockOutPlayer(game, player) {
  game.io.sfx('ko');
  game.io.sfx('voiceHero', false, { vol: 1.1, rate: 0.85, x: player.x });
  game.slowMotion = 40;
  endCombo(game);
}

// neither a wader nor one who yields is thrown, and a flier's wings hold him where he is
function holdFast(fighter) {
  Object.assign(fighter, { airborne: false, vx: 0, vy: 0 });
  if (fighter.def.flies) {
    fighter.koBounced = true;
    takeRow(fighter, fighter.y);
  }
}

// a pair falls through its leader whichever of the two took the last blow, and neither is thrown
export function knockOut(game, struck, direction) {
  const fighter = struck.lead ?? struck;
  if (fighter.def.rests) {
    restPair(game, fighter);
    knockOutEnemy(game, fighter, direction);
    return;
  }

  const thrown = struck.airborne;
  fighter.state = 'ko';
  fighter.airborne = true;
  fighter.vy = -3.6;
  fighter.vx = direction * 2.4;
  fighter.stateTime = 0;
  fighter.koBounced = false;
  if (fighter.def?.wades || fighter.def?.yields) {
    holdFast(fighter);
  }

  if (fighter.def?.goesHome) {
    startYieldingHome(fighter, { direction, thrown });
  }

  fighter.move = null;
  fighter.hitboxActive = false;
  releaseToken(game, fighter);
  if (fighter.side === 'enemy') {
    knockOutEnemy(game, fighter, direction);
  } else {
    knockOutPlayer(game, fighter);
  }
}
