import { MISSIONS } from '../../src/data/missions/index.js';
import { startPlay } from '../../src/sim/stage/flow.js';
import { placeWaiting } from '../../src/sim/stage/spawn-enemy.js';
import { createScenarioGame } from './game-driver.js';
import { stand } from './ride-game.js';
import { runTicks } from './test-game.js';

export const SAMBOR_INDEX = MISSIONS.findIndex((mission) => mission.theme === 'samborPreiKuk');
export const WAKES_AFTER = 180;

export function setDown(game, fighter, x) {
  stand(game, fighter, x);
  fighter.move = null;
}

// the heroes just off the hoist on the Lion Terrace, the pair still asleep
export function arriveOnTerrace({ hero = 'moss', partner = null } = {}) {
  const game = createScenarioGame(hero, SAMBOR_INDEX, partner);
  startPlay(game);

  const zoneIndex = MISSIONS[SAMBOR_INDEX].zones.length - 1;
  const zone = MISSIONS[SAMBOR_INDEX].zones[zoneIndex];
  Object.assign(game.stage, { zoneIndex, waveIndex: -1, roadFrom: zone.left, spawnQueue: [] });
  Object.assign(game, { gateRun: null, arena: null });
  game.camera.x = zone.left;
  setDown(game, game.player, zone.left + 50);
  if (game.partner) {
    setDown(game, game.partner, zone.left + 70);
  }

  const lead = placeWaiting(game, 'singha', zone.waves[0].waitsAt);

  return { game, zone, lead, twin: lead.twin, at: (offset) => zone.left + offset };
}

// both lions are awake, but neither makes a move of its own and nothing is in the air, so a test sees
// only the blow it starts
export function standOff({ hero, share = 0.48, leadAt = 40, twinAt = 344, heroAt = 192 } = {}) {
  const scene = arriveOnTerrace({ hero });
  const { game, lead, twin, at } = scene;
  runTicks(game, WAKES_AFTER + 80);

  lead.hp = share * lead.maxHp;
  for (const lion of [lead, twin]) {
    lion.ai.kit = { readyAt: {}, ultReadyAt: Infinity, chain: null, opened: true };
    lion.ai.cooldown = Infinity;
  }

  setDown(game, lead, at(leadAt));
  setDown(game, twin, at(twinAt));
  setDown(game, game.player, at(heroAt));
  Object.assign(game.player, { hp: game.player.maxHp, invincible: 0 });
  Object.assign(game, { projectiles: [], shockwaves: [], rootStrikes: [], topples: [] });
  Object.assign(lead.ai.pair, { order: null, teamAt: Infinity, sameSide: -Infinity });

  return scene;
}
