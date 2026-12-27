import { MISSIONS } from '../../src/data/missions/index.js';
import { groundAt } from '../../src/sim/stage/terrain.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { openExit } from '../../src/sim/stage/exits.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { createTestGame } from './test-game.js';

const missionWithExit = (kind, onlyTheme) =>
  MISSIONS.findIndex(
    ({ theme, zones }) =>
      (!onlyTheme || theme === onlyTheme) && zones.some((zone) => zone.exit?.kind === kind),
  );

export const hasExit = (kind) => missionWithExit(kind) >= 0;

export function zoneWithExit(game, kind) {
  const zones = MISSIONS[game.missionIndex].zones;
  const index = zones.findIndex((zone) => zone.exit?.kind === kind);

  return { zone: zones[index], index };
}

export function stand(game, hero, x) {
  Object.assign(hero, {
    x,
    y: groundAt(game.terrain, x),
    vx: 0,
    vy: 0,
    airborne: false,
    state: 'idle',
  });
}

// a game on the first mission with an exit of this kind, or on the one named (`theme`), its zone with it cleared, the camera
// settled on its last screen and the hero off to one side of the exit
export function clearedZoneGame(kind, { partner, theme, ...options } = {}) {
  const game = createTestGame(options);
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, missionWithExit(kind, theme));
  startPlay(game);
  game.gateRun = null;

  const { zone, index } = zoneWithExit(game, kind);
  Object.assign(game.stage, { zoneIndex: index, waveIndex: zone.waves.length - 1, spawnQueue: [] });
  game.fighters = game.fighters.filter((fighter) => fighter.side === 'player');
  openExit(game, zone);

  game.camera.x = zone.exit.fromCameraX;
  stand(game, game.player, zone.exit.x - 60);
  if (game.partner) {
    stand(game, game.partner, zone.exit.x - 80);
  }

  return { game, zone, exit: zone.exit };
}
