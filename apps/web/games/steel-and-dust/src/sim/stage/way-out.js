import { VIEW_WIDTH } from '../../config.js';
import { SUMMARY } from '../../data/mission-summary.js';
import { isLastMission } from '../../data/missions/index.js';
import { missionOf } from './mission.js';

// the clear holds on the tick before its summary opens, its card down, while the hero runs off the
// road into its door; nothing is cued on this tick, so holding it sounds nothing twice.
// The last road has no next one to run to, and its hero stays in triumph
export const WAY_OUT_AT = SUMMARY.openAt - 1;

// a road's boss falls on its last screen, in sight of the door; a clear anywhere short of
// it goes on with the hero in triumph rather than send it running down the whole road
function doorOnScreen(game) {
  return missionOf(game).wayOut.face < game.camera.x + VIEW_WIDTH;
}

// a door stands open, so the hero runs straight for it
const SET_OFF = { way: 'out', phase: 'through', inDoorway: false, alpha: 1, lift: 0 };

// starts the hero's way out once the clear reaches it, and holds the clear till the hero is gone
export function holdForWayOut(game) {
  if (game.clearTime !== WAY_OUT_AT || isLastMission(game.missionIndex)) {
    return false;
  }

  if (!game.gateRun && doorOnScreen(game)) {
    game.gateRun = { ...SET_OFF };
  }

  return Boolean(game.gateRun) && game.gateRun.phase !== 'gone';
}
