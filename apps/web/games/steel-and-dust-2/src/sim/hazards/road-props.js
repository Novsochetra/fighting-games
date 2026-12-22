import { strikeCoversIn } from './covers.js';
import { lightKegsIn } from './kegs.js';
import { strikeLakeProps } from './lake-strikes.js';
import { flushLurkersIn } from './lurkers.js';
import { knockNestsIn } from './nests.js';
import { strikeShoresIn } from './topples.js';
import { crackTowersIn } from './towers.js';
import { fellTreesIn } from './trees.js';

// the hero's blows, slash waves and shockwaves set off what stands on the road where they reach,
// `direction` being the way the blow travels; a swing passes the things it has already struck,
// and one on a cover or a diver's reed knocks out the raider hiding there
export function strikeRoad(game, area, direction, struck = null) {
  lightKegsIn(game, area);
  strikeLakeProps(game, area, { direction, struck });
  fellTreesIn(game, area, direction);
  crackTowersIn(game, area, direction);
  knockNestsIn(game, area);
  strikeShoresIn(game, area);
  strikeCoversIn(game, area);
  flushLurkersIn(game, area);
}
