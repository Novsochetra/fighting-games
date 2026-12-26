import { BOAT_KINDS } from '../../data/boats.js';
import { screenEdges } from '../fighters/arena-bounds.js';

// its rope is slipped with this much water still ahead of its raft, so it is never run under a deck;
// it turns about over so many ticks, rising to a row further off, then swims away with the lake
export const SLIP = { gap: 78, turns: 30, rise: 24, swim: 0.5, off: 60 };

// how far out from the deck the raft berthed ahead of this one reaches; nothing for the first
function takenAhead({ berth, width }, { bowOver = width / 2 }) {
  return berth ? width * berth - bowOver : 0;
}

function isSlipped(boat) {
  const { state, side, x, width, target } = boat;
  const taken = takenAhead(boat, BOAT_KINDS[boat.kind]);
  const gap = side < 0 ? target.x - taken - x - width : x - target.x - target.width - taken;

  return state !== 'racing' || gap < SLIP.gap;
}

// the animal is let go well before its raft comes alongside, or breaks up before that: nobody hurts
// it
export function freeAnimals(game, gallop) {
  for (const boat of game.boats) {
    const { puller } = BOAT_KINDS[boat.kind];
    if (puller && boat.raiders && !boat.freed && isSlipped(boat)) {
      boat.freed = true;
      const facing = boat.side > 0 ? -1 : 1;
      const end = facing > 0 ? boat.x + boat.width : boat.x;
      const x = end + facing * puller.lead;
      gallop.loose.push({ x, y: boat.y, from: boat.y, facing, time: 0 });
    }
  }
}

// how far through its turn it is, all the way round at 1; one already headed astern has none to make
export const turnOf = ({ time, facing }) => (facing < 0 ? 1 : Math.min(1, time / SLIP.turns));

function swim(animal, { run, passed }) {
  const share = turnOf(animal);
  animal.time += 1;
  animal.x += (1 - share) * run.step - share * (passed + SLIP.swim);
  animal.y = animal.from - Math.round(SLIP.rise * Math.min(1, animal.time / SLIP.turns));
}

export function driftLoose(game, gallop, passed) {
  const { left } = screenEdges(game);
  gallop.loose.forEach((animal) => swim(animal, { run: gallop.run, passed }));
  gallop.loose = gallop.loose.filter(({ x }) => x > left - SLIP.off);
}
