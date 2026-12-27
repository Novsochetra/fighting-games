import { giveBreath } from '../breath.js';
import { missionOf } from './mission.js';

// on a road that asks (`raiderFlash` on its mission) each raider who has no way of his own is lit by a blow in that one
function litAsHere(game, raider) {
  const { def } = raider;
  const flash = def.flash ?? missionOf(game).raiderFlash;

  if (flash !== def.flash) {
    raider.def = { ...def, flash };
  }

  return raider;
}

export const asOnThisRoad = (game, raider) => giveBreath(game, litAsHere(game, raider));
