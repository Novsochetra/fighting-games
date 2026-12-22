import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { SAMBOR, zoneOf } from './sambor-route.js';
import { createTestGame } from './test-game.js';

export const RAFT = zoneOf('raft');

// the hero stepped onto the first of the two rafts at the landing, none of the waves come yet
export function ferryGame() {
  const game = createTestGame();
  selectMission(game, SAMBOR.index);
  startPlay(game);
  game.gateRun = null;

  const [first] = game.boats;
  Object.assign(game.stage, { zoneIndex: RAFT, waveIndex: -1, spawnQueue: [] });
  Object.assign(game.player, { x: first.x + 40, y: first.y, facing: 1 });
  game.camera.x = SAMBOR.zones[RAFT].left;

  return game;
}
