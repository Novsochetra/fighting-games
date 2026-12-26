import { clamp } from '../../lib/math.js';

// half as long as a board lies, how long one that came down across the end of a deck lies there, and
// px a tick it slides off it then
const BOARD = { half: 16, rests: 14, slides: 0.8 };

const lyingOn = (raft, { floor, landed, floats }) =>
  landed && !floats ? [raft, ...raft.roofs].find(({ y }) => y === floor) : null;

// how far its end sticks out over the end of its deck, less than nothing on the left
const overEnd = ({ x, width }, gear) =>
  Math.max(0, gear.x + BOARD.half - x - width) - Math.max(0, x + BOARD.half - gear.x);

// what came down across the end of a deck tips off it, onto the deck under it or into the lake; gear
// its owner means to take up again (`by`) is held whole on the deck (`within`), near him
export function settleGear(game, raft) {
  for (const gear of game.effects.filter(({ kind }) => kind === 'gear')) {
    const deck = lyingOn(raft, gear);
    const past = deck ? overEnd(deck, gear) : 0;
    if (gear.by) {
      gear.within = deck && [deck.x + BOARD.half, deck.x + deck.width - BOARD.half];
    } else if (past && gear.time > BOARD.rests) {
      gear.x += clamp(past, -BOARD.slides, BOARD.slides);
    }
  }
}
