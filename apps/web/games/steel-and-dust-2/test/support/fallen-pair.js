import { knockOut } from '../../src/sim/combat/knock-out.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { stand } from './ride-game.js';
import { createTestGame, runTicks } from './test-game.js';

export const VIEW = 384;

// two heroes in a zone of a mission with its last wave called, `offsets` from its left wall
export function pairOn(mission, scene, offsets) {
  const game = createTestGame();
  startCoop(game, 'ember');
  selectMission(game, mission.index);
  startPlay(game);
  game.gateRun = null;

  const index = scene ? mission.zones.findIndex((zone) => zone.scene === scene) : 0;
  const zone = mission.zones[index];
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.arena = { left: zone.left, right: zone.right };
  runTicks(game, 2);
  [game.player, game.partner].forEach((hero, i) => stand(game, hero, zone.left + offsets[i]));
  game.camera.x = zone.left + offsets[0] - VIEW / 2;

  return { game, zone };
}

export function knockOutForGood(game, hero) {
  game.lives = 1;
  hero.hp = 0;
  knockOut(game, hero, 1);
  for (let i = 0; i < 400 && !hero.out; i++) {
    runTicks(game, 1);
  }
}

// kept from every fight, and the wave that would come held back
export function quietly(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    game.stage.waveDelay = 0;
    game.fighters = game.fighters.filter(({ side }) => side === 'player');
    runTicks(game, 1);
  }
}

const STEP = 60;

// down the road in steps the camera can follow, and no more of them than the way takes: a hero the screen holds back
// never gets there
export function moveDownRoad(game, hero, to) {
  const steps = Math.ceil((to - hero.x) / STEP) + 1;
  for (let i = 0; i < steps && hero.x < to - 1; i++) {
    stand(game, hero, Math.min(to, hero.x + STEP));
    quietly(game, 16);
  }
}
