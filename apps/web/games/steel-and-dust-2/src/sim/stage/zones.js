import { COLORS } from '../../art/colors.js';
import { crossesAlone } from '../../data/boats.js';
import { ENEMY_TYPES } from '../../data/enemies/enemy-types.js';
import { showBanner } from '../fx/effects.js';
import { isConvoy } from '../hazards/boat-motion.js';
import { stillCrossing as warBoatIsOut } from '../hazards/crossing.js';
import { postRaiders } from '../hazards/posts.js';
import { gallopCalls } from '../gallop/calls.js';
import { pendingAmbushes, startAmbush } from './ambush.js';
import { openExit, updateExit } from './exits.js';
import { keepBossOnDeck, updateTurnRaiders } from './boss-deck.js';
import { slideLock } from './lock-screen.js';
import { endLull } from './lull.js';
import { isFightOver } from './loot-time.js';
import { stepLiftOff } from './lift-off.js';
import { currentZone } from './mission.js';
import { isNextWaveDue } from './next-wave.js';
import { isBeforeHisWave, manPosts, relievePosts } from './posts.js';
import { callReinforcements } from './reinforcements.js';
import { releaseWave } from './release-wave.js';
import { openRoadOn } from './road-goes-on.js';
import { spawnEnemy, spawnWaiting } from './spawn-enemy.js';
import { holdsTheRoad } from '../wall/going-home.js';
import { wakeInWall } from '../wall/places.js';
import { leadHero } from '../coop/heroes.js';

const WAVE_PAUSE = 45;
export const GO = 'Go!';

// a raider still in the trees or under the sand stands in the zone as much as one on the road
export function standingEnemies(game) {
  const standing = game.fighters.filter(
    (one) => holdsTheRoad(one) && !isBeforeHisWave(game, one),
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
  // a boss who has his zone to himself is named, not his zone
  if (!zone.boss || zone.waves.length > 1) {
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
    if (wakeInWall(game, next)) {
      return;
    }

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
  showBanner(game, { text: GO, color: COLORS.amber, time: 60 });
  game.io.sfx('go');
}

// a lone boat carries its heroes on after its last raider: the zone is theirs until it has landed, or
// the next one's wind would blow over them out on the way
const stillCrossing = (game) => {
  const convoy = game.boats.filter(
    (boat) => isConvoy(boat) && boat.convoy === game.stage.zoneIndex,
  );

  const isOnItsWay =
    crossesAlone(convoy.map(({ kind }) => kind)) && convoy[0].x < convoy[0].mooring;

  return isOnItsWay || warBoatIsOut(game);
};

function advanceWaves(game, zone) {
  const { stage } = game;
  const standing = standingEnemies(game);
  const waiting = stage.spawnQueue.length > 0;
  const beaten = !waiting && standing === 0 && stage.waveIndex >= zone.waves.length - 1;
  const cleared = beaten && !stillCrossing(game);
  const isDue = zone.gallop ? gallopCalls : isNextWaveDue;
  const ready = !waiting && isDue(game, standing, zone);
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

  slideLock(game);
  spawnFromQueue(game);
  if (isFightOver(game)) {
    openRoadOn(game);
    return;
  }

  updateTurnRaiders(game, currentZone(game));
  keepBossOnDeck(game, currentZone(game));
  advanceWaves(game, currentZone(game));
  callReinforcements(game);
  endLull(game);
}
