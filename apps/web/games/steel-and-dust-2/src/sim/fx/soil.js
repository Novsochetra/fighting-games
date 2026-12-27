import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { currentZone, missionOf } from '../stage/mission.js';
import { addPoolSplash } from '../summons/splashes.js';
import { puffSoil } from './canopy-fx.js';
import { addLyingDust } from './lying-dust.js';
import { dustColor, isInWater } from './particles.js';

// a road's own strips of dust under feet, on its mission or on a zone of another stone (`footDust`)
export const ownFeet = (game) => currentZone(game)?.footDust ?? missionOf(game).footDust;

// what a leap off the road's stones raises: a road with its own dust under feet has it zone by zone
export const soilOf = (game) =>
  ownFeet(game) ? dustColor(game) : PAINTED_THEMES[missionOf(game).theme].ground.sand;

// and what comes up where the one who leapt lands: on such a road its own strip, or the water he lands in
export function puffWhereHeLands(game, { x, y }) {
  const own = ownFeet(game);
  if (!own) {
    puffSoil(game, { x, y, soil: soilOf(game) });

    return;
  }

  const { poolSplash } = missionOf(game);
  if (poolSplash && isInWater(game, { x, y })) {
    addPoolSplash(game, poolSplash.stone, x);
  } else {
    addLyingDust(game, { sprite: own.lands, x, y });
  }
}
