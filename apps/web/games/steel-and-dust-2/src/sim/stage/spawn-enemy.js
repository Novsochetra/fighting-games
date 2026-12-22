import { COLORS } from '../../art/colors.js';
import { PAIR_HP_SHARE, bossHpOn } from '../../data/boss-toughness.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { giveTwin, layToSleep, wakeLead } from '../bosses/pair.js';
import { createFighter } from '../fighters/create-fighter.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { shake } from '../fx/camera-fx.js';
import { showBanner } from '../fx/effects.js';
import { drownedBetween } from '../hazards/flood-shore.js';
import { refreshPose } from '../pose/refresh-pose.js';
import { isFinalBoss, isMissionBoss } from './mission.js';
import { startSurfacing, surfaceSpot } from './surfacing.js';
import { groundAt, waterBetween } from './terrain.js';
import { heroNear } from '../coop/heroes.js';

// a raider walks in from this far outside the screen to this far inside it (arena-bounds.js)
const ENTRY_OUTSIDE = 18;
const ENTRY_INSIDE = 10;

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
  refreshPose(raider);
  game.fighters.push(raider);

  return raider;
}

function entryX(game, side) {
  const { left, right } = screenEdges(game);

  return side < 0 ? left - ENTRY_OUTSIDE : right + ENTRY_OUTSIDE;
}

// a raider never walks in over a moat: one due in across the water comes in from the other side
function entrySide(game, side) {
  const x = entryX(game, side);
  const path = ENTRY_OUTSIDE + ENTRY_INSIDE;
  const [from, to] = side < 0 ? [x, x + path] : [x - path, x];

  const wet = waterBetween(game.terrain, from, to) || drownedBetween(game.terrain, from, to);

  return wet ? -side : side;
}

function announceBoss(game, boss) {
  showBanner(game, {
    text: boss.def.name,
    color: COLORS.red,
    time: 140,
    sub: bossTitle(game, boss),
  });
  game.io.sfx('boom');
  shake(game, 3, 20);
}

function meetBoss(game, enemy) {
  if (enemy.def.boss) {
    growBossHp(game, enemy);
    giveTwin(game, enemy);
    wakeLead(game, enemy);
    game.boss = enemy;
    announceBoss(game, enemy);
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
  const from = entrySide(game, side);
  const x = type.surfaces ? surfaceSpot(game, type) : entryX(game, from);
  const enemy = createFighter('enemy', kind, x, groundAt(game.terrain, x));
  Object.assign(enemy, { facing: from < 0 ? 1 : -1, entering: true, state: 'walk' });

  if (type.surfaces) {
    startSurfacing(game, enemy);
  }

  refreshPose(enemy);
  game.fighters.push(enemy);
  meetBoss(game, enemy);
}
