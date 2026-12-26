import { DIP } from '../../data/gallop-boarding.js';
import { BALAHA } from '../../data/gallop-run.js';
import { addPrint } from './prints.js';

const HEAVY = new Set(['down', 'ko', 'juggle']);

const deckUnder = (raft, { x, y }) =>
  [raft, ...(raft.roofs ?? [])].find(
    (deck) => y === deck.y && x >= deck.x && x <= deck.x + deck.width,
  );

// a weight that comes on the raft presses it into the water, and the jars throw the wave out
export function pressDown(gallop, x, heavy = 1) {
  gallop.dips.push({ time: 0, by: DIP.depth * heavy });
  for (const out of [-11, 11]) {
    addPrint(gallop, { kind: 'ring', x: x + out, y: BALAHA.waterY + 2 });
  }
}

function press(gallop, fighter, isRoof) {
  const heavy = HEAVY.has(fighter.state) || fighter.def?.shield ? DIP.heavy : 1;
  pressDown(gallop, fighter.x, heavy);
  if (isRoof) {
    gallop.rustle = 0;
  }
}

export function weighDown(game, gallop, raft) {
  const { aloft } = gallop;
  for (const fighter of game.fighters) {
    const deck = fighter.airborne ? null : deckUnder(raft, fighter);
    if (deck && aloft.has(fighter)) {
      press(gallop, fighter, deck !== raft);
    }
  }

  gallop.aloft = new Set(game.fighters.filter(({ airborne }) => airborne));
  gallop.dips.forEach((dip) => {
    dip.time += 1;
  });
  gallop.dips = gallop.dips.filter(({ time }) => time < DIP.ticks);
  gallop.rustle += 1;
}

export const dipOf = ({ dips }) =>
  dips.reduce(
    (sum, { time, by }) => sum + by * Math.sin(time * DIP.rate) * Math.exp(-time / DIP.eases),
    0,
  );
