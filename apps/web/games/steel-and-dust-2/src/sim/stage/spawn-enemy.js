import { COLORS } from '../../art/colors.js';
import { PAIR_HP_SHARE, bossHpOn } from '../../data/boss-toughness.js';
import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { giveTwin, layToSleep, wakeLead } from '../bosses/pair.js';
import { createFighter } from '../fighters/create-fighter.js';
import { gapOfFriends } from '../fighters/separate.js';
import { takeRow } from '../fighters/hover.js';
import { shake } from '../fx/camera-fx.js';
import { showBanner } from '../fx/effects.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { isFinalBoss, isMissionBoss, missionOf } from './mission.js';
import { joinCrew } from './crew.js';
import { entryRow } from './deck-entry.js';
import { isBarred, wayIn } from './entry-spots.js';
import { asOnThisRoad } from './raider-flash.js';
import { startSurfacing, surfaceSpot } from './surfacing.js';
import { groundAt } from './terrain.js';
import { heroNear } from '../coop/heroes.js';

// a flier comes in this high over the road, his crown under the health bars
const FLIES_IN = 36;
// one who comes `unseen` is so far off the screen that no wing of his shows before his greeting
const UNSEEN = 96;

function bossTitle(game, boss) {
  if (isFinalBoss(game, boss)) {
    return 'Final boss';
  }

  return isMissionBoss(game, boss) ? 'Boss' : 'Mid-boss';
}

// a kit may give its boss more health against two heroes (`hpForTwo`)
function growBossHp(game, boss) {
  const { hp: ownHp, twin } = boss.def;
  const alone = bossHpOn(missionOf(game).slot, twin ? ownHp * PAIR_HP_SHARE : ownHp);
  const more = (game.partner && BOSS_KITS[boss.kind]?.hpForTwo) || 1;
  const hp = Math.round(alone * more);
  Object.assign(boss, { hp, maxHp: hp, hpLag: hp });
}

// an ambushing raider comes into the fight where it is put, already inside the screen
export function spawnRaiderAt(game, kind, { x, y }) {
  const raider = asOnThisRoad(game, createFighter('enemy', kind, x, y));

  raider.facing = heroNear(game, x).x >= x ? 1 : -1;
  joinCrew(game, raider);
  refreshPose(raider);
  game.fighters.push(raider);

  return raider;
}

// one due in by a way that is barred comes in from the other side, but for one with a pole to vault the
// water from the bank beyond (`vaults`); a shield bearer is brought in ahead of the road (`fromAhead`),
// where his board is between him and the hero
function entrySide(game, side, { vaults, fromAhead }) {
  if (vaults) {
    return side;
  }

  const due = fromAhead ? 1 : side;

  return isBarred(game, due) ? -due : due;
}

// two let in at once would walk in as one: on a road whose raiders keep apart (`raidersApart` on its mission) the
// next stands behind whoever still waits out there
function standBehindOthers(game, enemy) {
  const road = missionOf(game);
  if (!road.raidersApart || enemy.def.boss || enemy.def.surfaces) {
    return;
  }

  const outward = -enemy.facing;
  game.fighters
    .filter((one) => one.side === 'enemy' && one.entering && one.facing === enemy.facing)
    .sort((one, other) => (one.x - other.x) * outward)
    .forEach((one) => {
      const short = gapOfFriends(one, enemy, road) - (enemy.x - one.x) * outward;
      if (short > 0 && Math.abs(one.x - enemy.x) < gapOfFriends(one, enemy, road)) {
        enemy.x += short * outward;
      }
    });
  enemy.y = entryRow(game, enemy.x);
}

export function showBossCard(game, boss, { color = COLORS.red, x } = {}) {
  const { name, namePlace: place } = boss.def;
  showBanner(game, { text: name, color, time: 140, sub: bossTitle(game, boss), x, place });
}

export function announceBoss(game, boss) {
  showBossCard(game, boss);
  game.io.sfx('boom');
  shake(game, 3, 20);
}

function meetBoss(game, enemy) {
  if (enemy.def.boss) {
    growBossHp(game, enemy);
    giveTwin(game, enemy);
    wakeLead(game, enemy);
    game.boss = enemy;
    // one who `comesLate` shows her own card once she is there to see, and one who comes up out of the
    // pools is named once it is seen (bosses/false-naga-rise.js)
    if (!enemy.def.callsHimself && !enemy.def.comesLate && !enemy.def.inPools) {
      announceBoss(game, enemy);
    }
  }
}

export function placeWaiting(game, kind, x) {
  const waiting = spawnRaiderAt(game, kind, { x, y: groundAt(game.terrain, x) });
  layToSleep(game, waiting);

  return waiting;
}

export function spawnWaiting(game, kind, x) {
  const there = game.fighters.find((fighter) => fighter.kind === kind && fighter.state !== 'ko');
  const boss = there ?? placeWaiting(game, kind, x);
  if (!there && boss.def.wades) {
    startSurfacing(game, boss);
  }

  meetBoss(game, boss);
}

function comeFlying(enemy, { unseen }) {
  takeRow(enemy, enemy.y - FLIES_IN);
  if (unseen) {
    Object.assign(enemy, { x: enemy.x - enemy.facing * UNSEEN, entering: false, state: 'idle' });
  }
}

export function spawnEnemy(game, kind, side) {
  const type = ENEMY_TYPES[kind];
  const from = wayIn(game, entrySide(game, side, type), type);
  const x = type.surfaces ? surfaceSpot(game, type) : from.x;
  const enemy = asOnThisRoad(game, createFighter('enemy', kind, x, entryRow(game, x)));
  Object.assign(enemy, { facing: from.side < 0 ? 1 : -1, entering: true, state: 'walk' });
  enemy.byBridge = from.byBridge;
  enemy.byDeck = Boolean(missionOf(game).raidersKeepDry);
  joinCrew(game, enemy);

  standBehindOthers(game, enemy);

  if (type.surfaces) {
    startSurfacing(game, enemy);
  }

  if (type.flies) {
    comeFlying(enemy, type.flies);
  }

  // one who `hangs` comes down out of the sky in his own time, and is not walked in
  if (type.hangs) {
    Object.assign(enemy, { entering: false, state: 'idle' });
  }

  refreshPose(enemy);
  game.fighters.push(enemy);
  meetBoss(game, enemy);

  return enemy;
}
