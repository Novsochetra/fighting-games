import { isLastMission } from '../data/missions/road.js';
import { clamp } from '../lib/math.js';
import { commitScore, endCombo } from './combat/combo.js';
import { lineOf } from './brains/enemy/line-order.js';
import { updateMirages } from './bosses/mirage-run.js';
import { directPairs } from './bosses/pair-director.js';
import { resolveHits } from './combat/resolve-hits.js';
import { arenaBounds } from './fighters/arena-bounds.js';
import { settleFooting } from './fighters/footing.js';
import { separateFighters } from './fighters/separate.js';
import { followFloor } from './fighters/terrain-motion.js';
import { updateFighter } from './fighters/update-fighter.js';
import { shedHeroAura } from './fx/hero-aura.js';
import { updateEffects } from './fx/update-effects.js';
import { tankSmoke } from './fx/tank-smoke.js';
import { updateFlood } from './hazards/flood.js';
import { updateMoat } from './hazards/moat.js';
import { updateProjectiles } from './hazards/projectiles.js';
import { updateRoadHazards } from './hazards/road-hazards.js';
import { updateShockwaves } from './hazards/shockwaves.js';
import { updateHints } from './hints.js';
import { ageBuffer } from './input/read-input.js';
import { updateLoot } from './items/loot.js';
import { updatePickups } from './items/pickups.js';
import { updateCamera } from './stage/camera.js';
import { enterNextMission } from './stage/flow.js';
import { cueHandoff } from './stage/handoff-cues.js';
import { isFightOver, updateLootTime } from './stage/loot-time.js';
import { crowdRulesOf } from './stage/mission.js';
import { endRun } from './stage/run-end.js';
import { updateSummons } from './summons/update-summons.js';
import { BANNER_FOREVER, CLEAR_TICKS } from './stage/stage-clear.js';
import { cueSummary } from './stage/summary-cues.js';
import { holdForWayOut } from './stage/way-out.js';
import { updateZones } from './stage/zones.js';
import { isRiding } from './stage/exits.js';
import { stepRide } from './stage/ride.js';
import { isFightingRide } from './stage/ride-fights.js';
import { ultCaster } from './coop/heroes.js';
import { keepPartnerOnRoad } from './coop/partner.js';

function updateWorld(game) {
  for (const fighter of game.fighters) {
    updateFighter(game, fighter);
  }

  resolveHits(game);
  separateFighters(game.fighters, game.terrain, crowdRulesOf(game), lineOf(game));
  updateShockwaves(game);
  updateProjectiles(game);
  // from a ride's deck the road ahead is only a picture yet, its hazards with it
  if (!isRiding(game)) {
    updateRoadHazards(game);
  }

  updateMirages(game);
  directPairs(game);
  updateSummons(game);
  updatePickups(game);
  updateLoot(game);
  updateEffects(game);
  for (const fighter of game.fighters) {
    const bounds = arenaBounds(game, fighter);
    if (!fighter.entering) {
      fighter.x = clamp(fighter.x, bounds.min, bounds.max);
    }

    followFloor(game.terrain, fighter);
  }

  settleFooting(game);
  updateMoat(game);
  updateFlood(game);
  game.fighters = game.fighters.filter((fighter) => !fighter.removed);
  if (game.boss && game.boss.removed) {
    game.boss = null;
  }
}

function advanceClearScreen(game) {
  if (!game.clearTime || holdForWayOut(game)) {
    return;
  }

  game.clearTime++;
  if (game.clearTime <= CLEAR_TICKS || game.mode !== 'play') {
    return;
  }

  // coins taken over the loot time came after the boss's fall committed the score
  commitScore(game);
  if (isLastMission(game.missionIndex)) {
    game.mode = 'clear';
    game.io.sfx('clear');
    endRun(game, true);
  } else {
    enterNextMission(game);
  }
}

function countDown(game) {
  const { combo } = game;
  if (combo.timer > 0 && --combo.timer === 0) {
    endCombo(game);
  }

  if (combo.bump > 0) {
    combo.bump--;
  }

  if (game.goArrowTime > 0) {
    game.goArrowTime--;
  }

  updateLootTime(game);
  ageBanner(game);
  advanceClearScreen(game);
  cueHandoff(game);
  cueSummary(game);
}

function ageBanner(game) {
  const { banner } = game;
  if (!banner) {
    return;
  }

  banner.age++;
  if (banner.time < BANNER_FOREVER && --banner.time <= 0) {
    game.banner = null;
  }
}

// on a ride the world between the zones is only a picture: nothing fights and the clock waits, but
// for a ride that raiders come aboard
function rideOn(game) {
  stepRide(game);
  if (isFightingRide(game)) {
    game.playTime += game.mode === 'play' ? 1 : 0;
    updateWorld(game);
    shedHeroAura(game);
  }

  countDown(game);
}

// during the ultimate's freeze only the hero who cast it moves
export function simulateStep(game) {
  ageBuffer(game);
  if (game.ultFreeze > 0) {
    game.ultFreeze--;
    updateFighter(game, ultCaster(game) ?? game.player);
    updateEffects(game);
    return;
  }

  if (isRiding(game)) {
    rideOn(game);
    return;
  }

  // the clock waits while the hero runs onto the road on its own
  if (game.mode === 'play' && !isFightOver(game) && !game.gateRun) {
    game.playTime++;
  }

  updateZones(game);
  keepPartnerOnRoad(game);
  updateWorld(game);
  updateCamera(game);
  updateHints(game);
  countDown(game);
  tankSmoke(game);
  shedHeroAura(game);
}
