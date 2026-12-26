import { COLORS } from '../../art/colors.js';
import { PAIR_HP_SHARE, bossHpOn } from '../../data/boss-toughness.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { giveTwin, layToSleep, wakeLead } from '../bosses/pair.js';
import { createFighter } from '../fighters/create-fighter.js';
import { shake } from '../fx/camera-fx.js';
import { showBanner } from '../fx/effects.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { isFinalBoss, isMissionBoss } from './mission.js';
import { joinCrew } from './crew.js';
import { isBarred, wayIn } from './entry-spots.js';
import { startSurfacing, surfaceSpot } from './surfacing.js';
import { groundAt } from './terrain.js';
import { heroNear } from '../coop/heroes.js';

function bossTitle(game, boss) {
  if (isFinalBoss(game, boss)) {
    return 'Final boss';
  }

  return isMissionBoss(game, boss) ? 'Boss' : 'Mid-boss';
}

function growBossHp(game, boss) {
  const { hp: ownHp, twin } = boss.def;
  const hp = bossHpOn(game.missionIndex, twin ? ownHp * PAIR_HP_SHARE : ownHp);
  Object.assign(boss, { hp, maxHp: hp, hpLag: hp });
}

// an ambushing raider comes into the fight where it is put, already inside the screen
export function spawnRaiderAt(game, kind, { x, y }) {
  const raider = createFighter('enemy', kind, x, y);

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

export function showBossCard(game, boss, { color = COLORS.red, x } = {}) {
  showBanner(game, { text: boss.def.name, color, time: 140, sub: bossTitle(game, boss), x });
}

function announceBoss(game, boss) {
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
    if (!enemy.def.comesLate && !enemy.def.inPools) {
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

export function spawnEnemy(game, kind, side) {
  const type = ENEMY_TYPES[kind];
  const from = wayIn(game, entrySide(game, side, type), type);
  const x = type.surfaces ? surfaceSpot(game, type) : from.x;
  const enemy = createFighter('enemy', kind, x, groundAt(game.terrain, x));
  Object.assign(enemy, { facing: from.side < 0 ? 1 : -1, entering: true, state: 'walk' });
  enemy.byBridge = from.byBridge;
  joinCrew(game, enemy);

  if (type.surfaces) {
    startSurfacing(game, enemy);
  }

  refreshPose(enemy);
  game.fighters.push(enemy);
  meetBoss(game, enemy);

  return enemy;
}
