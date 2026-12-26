import { gridOf } from './25-neak-pean-grid.js';

const { at } = gridOf(12);

// a bed under the screen's last row
const UNSEEN = -32;
// no bed: the clear water goes down into the dark
const DEEP = null;

// an opening under the causeway, a block a column: its undersides, and the bed under each. The stones
// a kit hangs under a vault hang no lower than a run's nearest bed lets them, so each run has one:
// under the screen, or behind the rubble the dressing heaps at the piers
const bay = (first, undersides, beds) =>
  undersides.map((underside, i) => {
    const bed = beds[i] ?? DEEP;

    return [at(first + i), at(first + i + 1), underside, ...(bed === DEEP ? [] : [bed])];
  });

export const CAUSEWAY_BAYS = [
  // two low mouths under the landing
  ...bay(-8, [-16, -8, -8, -16], [UNSEEN, UNSEEN, UNSEEN, UNSEEN]),
  // the quay and the span stand on their painted arches; the wall goes in behind their outer piers
  ...bay(10, Array(8).fill(32), Array(8).fill(UNSEEN)),
  ...bay(34, Array(8).fill(48), Array(8).fill(UNSEEN)),
];
