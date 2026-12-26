import { announceTechnique } from '../fx/technique-announce.js';
import { castComboShadows } from './fire-shadows.js';
import { releaseComboFireflies } from './fireflies.js';
import { pounceComboLions } from './lions.js';
import { raiseComboPillars } from './pillars.js';
import { raiseComboSoldiers } from './soldiers.js';
import { chargeComboStags } from './stags.js';
import { raiseComboThorns } from './thorns.js';

// a Shade's style marks some moves with a signature that fires on the strike's first active frame
export const SIGNATURE_STRIKES = [
  [(_fighter, move) => move.technique, announceTechnique],
  [
    (_fighter, move) => move.thorns,
    (game, fighter, move) =>
      raiseComboThorns(game, fighter, {
        count: move.thorns,
        ring: move.thornRing,
        ahead: move.thornsAhead,
      }),
  ],
  [
    (_fighter, move) => move.fireflies,
    (game, fighter, move) => releaseComboFireflies(game, fighter, move.fireflies),
  ],
  [
    (_fighter, move) => move.stags,
    (game, fighter, move) => chargeComboStags(game, fighter, move.stags),
  ],
  [
    (_fighter, move) => move.pillars,
    (game, fighter, move) =>
      raiseComboPillars(game, fighter, { count: move.pillars, ring: move.pillarRing }),
  ],
  [
    (_fighter, move) => move.lions,
    (game, fighter, move) => pounceComboLions(game, fighter, move.lions),
  ],
  [
    (_fighter, move) => move.soldiers,
    (game, fighter, move) => raiseComboSoldiers(game, fighter, move.soldiers),
  ],
  [(_fighter, move) => move.shadows, castComboShadows],
];
