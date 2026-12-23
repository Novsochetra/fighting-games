import { FENCE } from '../../src/data/lake-hazards.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { heroesOf } from '../../src/sim/coop/heroes.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { openExit } from '../../src/sim/stage/exits.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { floorBelow, isWall, platformUnder, waterAt } from '../../src/sim/stage/terrain.js';
import { tick } from '../../src/sim/tick.js';
import { stand } from './ride-game.js';
import { createTestGame } from './test-game.js';

export const BENG_MEALEA = MISSIONS.find((one) => one.theme === 'bengMealea');
export const zoneOf = (scene) => BENG_MEALEA.zones.findIndex((zone) => zone.scene === scene);

const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;
const LONGEST_WALK = 4000;
// the longest that raiders who come aboard hold a ride up
const ABOARD = 240;
const SIDE_BY_SIDE = 20;

const alone = (game) => {
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.stage.spawnQueue = [];
};

// the zone with its waves beaten, nobody in hiding and its thorns down, so only its ground is tried
export function clearedZone(scene, partner = null) {
  const index = zoneOf(scene);
  const game = createTestGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, BENG_MEALEA.index);
  startPlay(game);
  game.gateRun = null;

  const zone = BENG_MEALEA.zones[index];
  // the raiders who stand at posts in the zone and in the one a ride goes to are left out
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, posted: index });
  alone(game);
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));
  game.fences.forEach((fence) => Object.assign(fence, { hits: FENCE.hits }));

  return { game, zone };
}

const floorAhead = (game, hero, reach) =>
  floorBelow(game.terrain, hero.x + LOOK_AHEAD, hero.y - reach);

// he jumps where the floor ahead, a deck within a jump over him or the road, rises or falls by more
// than a step
function byTheUpperRoad(game, hero) {
  return { jump: Math.abs(hero.y - floorAhead(game, hero, JUMP_UP)) > STEP_UP, down: false };
}

function byTheLowRoad(game, hero) {
  const deck = platformUnder(game.terrain, hero.x, hero.y);
  const ahead = hero.x + LOOK_AHEAD;
  const isShut = isWall(game.terrain, ahead, hero.y) || waterAt(game.terrain, ahead) !== null;

  return deck && !deck.afloat ? { jump: true, down: true } : { jump: isShut, down: false };
}

function step(game, plan) {
  const { held, pressed } = game.input;
  const { jump, down } = plan(game, game.player);
  const jumps = jump && !game.player.airborne;

  Object.assign(held, { right: true, down, jump: jumps });
  pressed.jump = jumps;
  alone(game);

  tick(game);
}

// only a player's own inputs, so a gap he cannot cross fails the walk
function walk(game, to, plan) {
  const hero = game.player;
  const heights = new Set();
  for (let i = 0; i < LONGEST_WALK && hero.x < to; i++) {
    step(game, plan);
    if (!hero.airborne) {
      heights.add(hero.y);
    }
  }

  Object.assign(game.input.held, { right: false, down: false, jump: false });

  return heights;
}

export function walkZone(scene, { from, to, low = false }) {
  const { game, zone } = clearedZone(scene);
  stand(game, game.player, zone.left + from);
  Object.assign(game, { arena: null, camera: { ...game.camera, x: zone.left } });
  const heights = walk(game, zone.left + to, low ? byTheLowRoad : byTheUpperRoad);

  return { game, zone, heights, reached: game.player.x - zone.left };
}

export function boardRide(scene, partner = null) {
  const { game, zone } = clearedZone(scene, partner);
  openExit(game, zone);
  game.camera.x = zone.exit.fromCameraX;
  heroesOf(game).forEach((hero, i) => {
    stand(game, hero, zone.exit.x + zone.exit.width / 2 - i * SIDE_BY_SIDE);
  });

  return { game, zone };
}

export function rideOut(scene) {
  const { game, zone } = boardRide(scene);
  const { hp } = game.player;
  const longest = zone.exit.brace + zone.exit.ride + ABOARD;
  const kinds = new Set();
  for (let i = 0; i < longest && (i === 0 || game.stage.exit); i++) {
    tick(game);
    game.fighters
      .filter(({ side, posted, def }) => side === 'enemy' && !posted && !def.boss)
      .forEach(({ kind }) => {
        kinds.add(kind);
      });
    game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  }

  return { game, zone, hp, kinds };
}
