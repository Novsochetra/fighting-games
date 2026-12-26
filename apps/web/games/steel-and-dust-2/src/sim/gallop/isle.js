import { ISLE } from '../../data/gallop-scenery.js';
import { leadHero } from '../coop/heroes.js';

const LAST = ISLE.ofBeat[ISLE.ofBeat.length - 1];

// the island as near as the beat has it, once the tree that hides its coming is due
function dueStage({ beat, way, marks }) {
  const isDue = way >= marks[beat].way + ISLE.waits[beat];

  return ISLE.ofBeat[isDue ? beat : beat - 1];
}

export const coverX = ({ cover, run }) => ISLE.from - (run.way - cover.way) * ISLE.rate;

// the island comes nearer by the beats, a passing tree hiding each change; one set down past the
// lake finds it as near as it gets
export function updateIsle(game, gallop) {
  if (leadHero(game).x > gallop.lake.to && !gallop.cover) {
    gallop.isle = LAST;
    return;
  }

  const due = dueStage(gallop.run);
  if (due > gallop.isle && !gallop.cover) {
    gallop.cover = { stage: due, way: gallop.run.way };
  }

  if (gallop.cover) {
    const x = coverX(gallop);
    if (x < ISLE.behind[gallop.cover.stage - 1]) {
      gallop.isle = gallop.cover.stage;
    }

    if (x < ISLE.gone) {
      gallop.cover = null;
    }
  }
}
