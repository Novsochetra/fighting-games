import { cueGateDay } from '../stage/gate-day.js';
import { updateWallPlaces } from '../wall/update-wall.js';
import { updateSwingBlocks } from './swing-blocks.js';

export function updateEclipseRoad(game) {
  updateWallPlaces(game);
  updateSwingBlocks(game);
  cueGateDay(game);
}
