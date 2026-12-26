import { MISSIONS } from '../../src/data/missions/index.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { spawnRaiderAt } from '../../src/sim/stage/spawn-enemy.js';
import { floorBelow, groundAt } from '../../src/sim/stage/terrain.js';
import { routeGame, startAt } from './route-walker.js';
import { createTestGame, runTicks } from './test-game.js';

export const mission = MISSIONS.find((one) => one.theme === 'neakPean');
export const indexOf = (scene) => mission.zones.findIndex((zone) => zone.scene === scene);
export const raidersOf = (game) => game.fighters.filter(({ side }) => side === 'enemy');

const LOOK_AHEAD = 14;
const STEP_UP = 8;
const JUMP_UP = 32;

// a deck within a jump over the hero counts as the floor ahead, as the road does
export function jumpIsDue({ terrain, player }) {
  const ahead = floorBelow(terrain, player.x + LOOK_AHEAD, player.y - JUMP_UP);

  return Math.abs(player.y - ahead) > STEP_UP && !player.airborne;
}

export function clearedZone(index, partner = null) {
  const game = createTestGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  game.covers.forEach((cover) => Object.assign(cover, { hider: null }));

  return { game, zone };
}

// a hero set on a zone of the road with no cover to leap from; `step` keeps him unhurt and calls no wave
export function standing(scene, hero) {
  const { game, at, zone } = routeGame('neakPean', indexOf(scene));
  startAt(game, at(hero));
  game.camera.x = at(hero) - 192;
  game.covers = [];
  const putAt = (kind, offset) =>
    spawnRaiderAt(game, kind, { x: at(offset), y: groundAt(game.terrain, at(offset)) });

  return { game, zone, at, putAt };
}

// raiders beside a hero on a pavement or a deck, [kind, px from him] each, on the same stones as he is
export function besideHero({ game, putAt }, hero, places) {
  return places.map(([kind, off]) => Object.assign(putAt(kind, hero + off), { y: game.player.y }));
}

export function step(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    Object.assign(game.player, { hp: game.player.maxHp, invincible: 9 });
    Object.assign(game.stage, { spawnQueue: [], waveDelay: 0 });
    runTicks(game, 1);
    each(i);
  }
}
