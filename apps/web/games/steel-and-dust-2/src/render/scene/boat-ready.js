import { BOAT_READY_COLORS } from '../../art/ride-colors.js';
import { BOAT_KINDS } from '../../data/boats.js';
import { drawExitArrow } from '../ride/exit-arrow.js';
import { drawMotes, drawRing } from '../ride/exit-cue.js';
import { drawLitBoards } from './lit-boards.js';

// just over a hero's head: a deck that stands high over the road would have it up behind the HUD
const ARROW_LIFT = 40;

// the ring over the deck of a boat that waits for its heroes, or its own boards lit (`boards` on its kind),
// gold where a lift's is amber: this one is theirs to board, and goes as soon as they are all aboard
export function drawBoatsReady(painter, { boats, tick }) {
  for (const boat of boats) {
    const { calls, boards } = BOAT_KINDS[boat.kind];
    if (calls && !boat.sailing) {
      const { x, width, y: floor } = boat;
      const spot = { x, width, floor, tick, colors: BOAT_READY_COLORS };

      drawMotes(painter, spot);
      if (boards) {
        drawLitBoards(painter, { ...spot, boards });
      } else {
        drawRing(painter, spot);
      }

      drawExitArrow(painter, { ...spot, lift: ARROW_LIFT });
    }
  }
}
