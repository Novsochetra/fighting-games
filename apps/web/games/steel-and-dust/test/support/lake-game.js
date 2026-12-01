import { MISSIONS } from '../../src/data/missions/index.js';
import { createFighter } from '../../src/sim/fighters/create-fighter.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { createTestGame, runTicks } from './test-game.js';

export const TONLE_SAP = MISSIONS.find((mission) => mission.theme === 'tonleSap');
export const zoneNamed = (label) => TONLE_SAP.zones.find((zone) => zone.label === label);
export const CHASE = TONLE_SAP.zones.findIndex((zone) => zone.lake);

// the Tonle Sap in play with only the hero on the road, every sound it asks for noted in `sounds`
export function createLakeGame() {
  const sounds = [];
  const game = createTestGame({ io: { sfx: (key) => sounds.push(key) } });
  selectMission(game, TONLE_SAP.index);
  startPlay(game);
  game.fighters = [game.player];
  sounds.length = 0;

  return { game, sounds };
}

export const convoyOf = (game) => game.boats.filter((boat) => !boat.raiders);

// the convoy under way with the hero on its second boat, the fight out on the water
export function createChaseGame() {
  const { game, sounds } = createLakeGame();
  const zone = TONLE_SAP.zones[CHASE];
  const [, second] = convoyOf(game);
  convoyOf(game).forEach((boat) => Object.assign(boat, { sailing: true }));
  Object.assign(game.player, { x: second.x + 30, y: second.y, facing: 1 });
  Object.assign(game.stage, { zoneIndex: CHASE, waveIndex: zone.waves.length, spawnQueue: [] });
  game.arena = { left: zone.left, right: zone.right };
  game.camera.x = second.x - 150;

  return { game, sounds, deck: second };
}

export function raiderOn(game, kind, { x, y }) {
  const raider = createFighter('enemy', kind, x, y);
  game.fighters.push(raider);

  return raider;
}

// runs the game with no raiders called in and the zone held where it is
export function hold(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    Object.assign(game.stage, { spawnQueue: [], waveDelay: 0 });
    runTicks(game, 1);
  }
}

// the same, with the hero kept alive
export function holdAlive(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.player.hp = game.player.maxHp;
    hold(game, 1);
  }
}
