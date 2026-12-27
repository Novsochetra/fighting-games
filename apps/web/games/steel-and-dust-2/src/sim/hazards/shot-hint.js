import { showHint } from '../hints.js';
import { missionOf } from '../stage/mission.js';

// both say how to meet a shot, so one of them is enough
const SAYS = { knife: 'sling', bolt: 'bolt' };

// a road without `namesBolts` gives the tip about knives for a bolt too, as its recorded run has it
export function hintAtShot(game, { kind }) {
  if (!missionOf(game).namesBolts) {
    showHint(game, 'sling');
  } else if (!game.hintsSeen.sling && !game.hintsSeen.bolt) {
    showHint(game, SAYS[kind]);
  }
}
