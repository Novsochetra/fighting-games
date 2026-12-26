import { FALSE_NAGA_FX_SPRITES } from '../data/false-naga-fx-sprites.js';
import { GALLOP_BOATS } from '../data/gallop-boats.js';
import { MISSIONS } from '../data/missions/index.js';
import { isOnRoad } from '../data/missions/road.js';
import { NEAK_PEAN_SPRITES } from '../data/neak-pean-sprites.js';

const NEAK_PEAN_SHEETS = new Set([
  ...Object.keys(NEAK_PEAN_SPRITES),
  ...Object.keys(GALLOP_BOATS),
  ...Object.keys(FALSE_NAGA_FX_SPRITES),
  ...['jadeSplash', 'npKnife', 'npReed', 'neakPeanDoor', 'neakPeanDoorOut'],
]);

// the sheets loaded as the game starts stay decoded for as long as it is open, so Neak Pean's, 13 MB of
// a phone's memory, are left out for as long as no player's road leads there
export function sheetsToLoad(sprites) {
  const leadsThere = isOnRoad(MISSIONS.findIndex(({ theme }) => theme === 'neakPean'));
  const sheets = Object.entries(sprites);

  return leadsThere ? sheets : sheets.filter(([name]) => !NEAK_PEAN_SHEETS.has(name));
}
