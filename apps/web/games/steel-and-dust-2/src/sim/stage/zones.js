import { COLORS } from '../../art/colors.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { showBanner } from '../fx/effects.js';
import { isPosted, postRaiders } from '../hazards/posts.js';
import { gallopCalls } from '../gallop/calls.js';
import { pendingAmbushes, startAmbush } from './ambush.js';
import { openExit, updateExit } from './exits.js';
import { keepBossOnDeck, updateTurnRaiders } from './boss-deck.js';
import { isFightOver } from './loot-time.js';
import { stepLiftOff } from './lift-off.js';
import { currentZone } from './mission.js';
import { manPosts, relievePosts } from './posts.js';
import { callReinforcements } from './reinforcements.js';
import { releaseWave } from './release-wave.js';
import { spawnEnemy, spawnWaiting } from './spawn-enemy.js';
import { leadHero } from '../coop/heroes.js';

const WAVE_PAUSE = 45;

// a raider still in the trees or under the sand stands in the zone as much as one on the road
export function standingEnemies(game) {
  const standing = game.fighters.filter(
    (fighter) => fighter.side === 'enemy' && fighter.state !== 'ko' && !fighter.posted,
  ).length;

  return standing + pendingAmbushes(game);
}

function enterZone(game) {
  const zone = currentZone(game);
  if (!zone || leadHero(game).x < zone.at) {
    return;
  }

  game.arena = { left: zone.left, right: zone.right };
  postRaiders(game, zone);
  // a first wave placed further in (its own `at`) waits for the hero to walk up to it, as the
  // later waves do
  if (zone.waves[0].at > zone.at) {
    Object.assign(game.stage, { waveIndex: -1, waveDelay: 0 });
  } else {
    Object.assign(game.stage, { waveIndex: 0, waveDelay: 0 });
    releaseWave(game, zone.waves[0]);
  }

  game.goArrowTime = 0;
  if (!zone.boss) {
    showBanner(game, { text: zone.label, color: COLORS.sand, time: 80 });
    game.io.sfx('go');
  }
}

function spawnFromQueue(game) {
  const queue = game.stage.spawnQueue;
  if (!queue.length) {
    return;
  }

  queue[0].delay--;
  if (queue[0].delay <= 0) {
    const next = queue.shift();

    // a raider that comes down on a rope always drops in, on any road (the Vine Raider)
    if (next.ambush || ENEMY_TYPES[next.kind].dropsIn) {
      startAmbush(game, { slot: 0, ...next, ambush: next.ambush ?? 'drop' });
    } else if (next.waitsAt !== undefined) {
      spawnWaiting(game, next.kind, next.waitsAt);
    } else {
      const { ai } = spawnEnemy(game, next.kind, next.side);
      if (next.braces) {
        ai.braces = next.braces;
      }
    }
  }
}

// a zone that ends in a lift or a floor that gives way holds on to its heroes until it carries
// them over (exits.js)
function leaveZone(game, zone) {
  if (zone.exit) {
    openExit(game, zone);
    return;
  }

  // no wave of the zone ahead has come until the hero walks into it, so its hidden raiders wait
  Object.assign(game.stage, { zoneIndex: game.stage.zoneIndex + 1, waveIndex: -1 });
  game.arena = null;
  game.goArrowTime = 200;
  showBanner(game, { text: 'Go!', color: COLORS.amber, time: 60 });
  game.io.sfx('go');
}

// in a wide zone the next wave comes once the hero walks up to it and at most one raider is
// left; on a single screen, and before and after one who is met `alone`, the field has to be clear
function nextWaveReady(game, standing, zone) {
  const { waveIndex } = game.stage;
  const wave = zone.waves[waveIndex + 1];
  const isMetAlone = wave?.alone || zone.waves[waveIndex]?.alone;
  const mostLeft = zone.screens > 1 && !isMetAlone ? 1 : 0;
  const fighting = standing - game.fighters.filter(isPosted).length;

  return wave && leadHero(game).x >= wave.at && fighting <= mostLeft;
}

function advanceWaves(game, zone) {
  const { stage } = game;
  const standing = standingEnemies(game);
  const waiting = stage.spawnQueue.length > 0;
  const cleared = !waiting && standing === 0 && stage.waveIndex >= zone.waves.length - 1;
  const ready = !waiting && (zone.gallop ? gallopCalls : nextWaveReady)(game, standing, zone);
  if (!cleared && !ready) {
    stage.waveDelay = 0;
    return;
  }

  if (++stage.waveDelay <= WAVE_PAUSE) {
    return;
  }

  stage.waveDelay = 0;
  if (cleared) {
    leaveZone(game, zone);
  } else {
    releaseWave(game, zone.waves[++stage.waveIndex]);
  }
}

export function updateZones(game) {
  stepLiftOff(game);
  if (game.stage.exit) {
    updateExit(game, currentZone(game));
    return;
  }

  manPosts(game);
  relievePosts(game);

  if (!game.arena) {
    enterZone(game);
    return;
  }

  spawnFromQueue(game);
  if (isFightOver(game)) {
    return;
  }

  updateTurnRaiders(game, currentZone(game));
  keepBossOnDeck(game, currentZone(game));
  advanceWaves(game, currentZone(game));
  callReinforcements(game);
}
