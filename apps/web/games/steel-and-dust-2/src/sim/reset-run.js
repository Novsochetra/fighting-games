import { difficultyOf } from '../data/difficulty.js';
import { START_LIVES } from '../data/player.js';
import { withBasins } from '../data/missions/basins.js';
import { missionAt } from '../data/missions/index.js';
import { firstMission } from '../data/missions/road.js';
import { createFighter } from './fighters/create-fighter.js';
import { takeOwnWeapon } from './fighters/loadout.js';
import { clearStorm } from './bosses/storm-front.js';
import { plankPlatforms } from './hazards/falling-planks.js';
import { bobbingDecks } from './hazards/bobbing-decks.js';
import { floatingDecks } from './hazards/flood-decks.js';
import { createRoadHazards } from './hazards/road-hazards.js';
import { slabDecks } from './hazards/roof-slabs.js';
import { toppleDecks } from './hazards/topples.js';
import { createCrates } from './items/crates.js';
import { refreshPose } from './pose/refresh-pose.js';
import { attachScarf } from './pose/scarf.js';
import { createFloods, hasFlood } from './stage/create-floods.js';
import { groundAt } from './stage/terrain.js';
import { createPartner, partnerStart } from './coop/partner.js';

const START_X = 70;

// each road scatters its loot its own way, the same way every time it is played
const lootSeedFor = (missionIndex) => (0x9e3779b9 + missionIndex * 0x85ebca6b) >>> 0;

function freshPlayer(terrain) {
  const player = createFighter('player', 'player', START_X, groundAt(terrain, START_X));
  player.facing = 1;
  attachScarf(player);

  return player;
}

// a run for two sets its partner on the road a step behind the player
function partnerFor(game, terrain) {
  return game.coop ? createPartner(game, terrain, partnerStart(START_X)) : null;
}

// blocks that fall and stay, and towers that come down as bridges, become decks as the run goes on
const gainsDecks = ({ fallingBlocks, timberProps = [], topples = [] }) =>
  [...fallingBlocks, ...timberProps].some((block) => block.stays) ||
  topples.some((topple) => topple.deck);

function ownDecks({ terrain }) {
  const platforms = bobbingDecks(terrain.platforms);

  return platforms === terrain.platforms ? terrain : { ...terrain, platforms };
}

// a road with boats, planks or roof stones that give way or things that fall and stay gets its own set
// of platforms for the run, as its boats move, its planks fall and its blocks and towers land, and one
// with a flood its own waters, as they rise
export function terrainFor(mission, hazards) {
  const terrain = hasFlood(mission)
    ? {
        ...mission.terrain,
        platforms: floatingDecks(mission.terrain.platforms),
        floods: withBasins(mission, createFloods(mission)),
      }
    : ownDecks(mission);

  const { boats, fallingPlanks, slabs, topples } = hazards;
  const runOwn = [
    ...boats,
    ...boats.flatMap(({ roofs = [] }) => roofs),
    ...plankPlatforms(fallingPlanks),
    ...toppleDecks(topples),
    ...slabDecks(slabs),
  ];
  if (!runOwn.length && !gainsDecks(hazards)) {
    return terrain;
  }

  return { ...terrain, platforms: [...terrain.platforms, ...runOwn] };
}

function resetWorld(game, player, missionIndex) {
  const mission = missionAt(missionIndex);
  const partner = partnerFor(game, mission.terrain);
  const hazards = createRoadHazards(mission);
  Object.assign(game, {
    fighters: partner ? [player, partner] : [player],
    player,
    partner,
    boss: null,
    particles: [],
    effects: [],
    floaters: [],
    shockwaves: [],
    projectiles: [],
    summons: [],
    pickups: [],
    loot: [],
    chests: [],
    lootFx: [],
    lootSeed: lootSeedFor(missionIndex),
    crates: createCrates(mission.crates),
    ...hazards,
    terrain: terrainFor(mission, hazards),
    arena: null,
    wingShadow: null,
    missionIndex,
  });
  clearStorm(game);
  game.stage = { zoneIndex: 0, waveIndex: -1, spawnQueue: [], waveDelay: 0, reinforcementTimer: 0 };
}

// the zoom amount, zoom target and shake amount survive a restart, as they always have
function resetCamera(camera) {
  camera.x = 0;
  camera.shakeTime = 0;
  camera.zoom.time = 0;
  camera.kickX = 0;
  camera.kickY = 0;
}

function resetScore(game) {
  Object.assign(game, {
    ultMeter: 0,
    heavyRefusedAt: -Infinity,
    fxSeed: 1,
    ultFreeze: 0,
    flashTime: 0,
    slashBandTime: 0,
    slowMotion: 0,
    banner: null,
    goArrowTime: 0,
    lootTime: 0,
    clearTime: 0,
    gateRun: null,
    wallSmashed: false,
    continues: 0,
    lives: START_LIVES,
    combo: { count: 0, timer: 0, damage: 0, bump: 0 },
    score: 0,
    coins: 0,
    missionLoot: { coin: 0, gem: 0, apple: 0 },
    coinStreak: { count: 0, timer: 0 },
    purseBump: 0,
    playTime: 0,
    attackTokens: difficultyOf(game.settings).tokens,
    newBestScore: false,
    hurtFlash: 0,
    comboResult: null,
    weaponPopup: 0,
    durabilityWarned: false,
  });
}

export function resetRun(game, missionIndex = firstMission()) {
  const player = freshPlayer(missionAt(missionIndex).terrain);
  resetWorld(game, player, missionIndex);
  resetCamera(game.camera);
  resetScore(game);
  takeOwnWeapon(game, player);
  refreshPose(player);
  if (game.partner) {
    takeOwnWeapon(game, game.partner);
    refreshPose(game.partner);
  }
}
