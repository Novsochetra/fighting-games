import {
  installPlayStart,
  testPlayPorts as playPorts,
} from '../../../../packages/map-editor/src/play-start.js';

const GAME = 'steel-and-dust';

export function installMapStart(window, game) {
  const spotNow = () => ({ map: game.missionIndex, x: game.player.x });
  const start = installPlayStart(window, { game: GAME, spotNow });

  return start && { mission: start.map, x: start.x };
}

export const testPlayPorts = (storage) => playPorts(storage, GAME);
