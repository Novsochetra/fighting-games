import { VIEW_WIDTH } from '../../../../src/config.js';
import { toppleSpan } from '../../../../src/data/topples.js';
import { standingShores } from '../../../../src/sim/hazards/topples.js';

const COMING_DOWN = new Set(['giving', 'falling']);

// a shore on a floor this far over his head is out of his reach from where he stands
const OVERHEAD = 24;

const bridges = (game) => (game.topples ?? []).filter((topple) => topple.deck);

// one standing on the near bank is struck from there: he does not climb back for it out of the gap
const isBehindHim = (topple, shore, x) => {
  const { from } = toppleSpan(topple);

  return shore.x <= from && x > from;
};

// a shore may stand behind him, in the bed he came over; those `leftUp` he could not get at
export function shoreToStrike(game, leftUp = new Set()) {
  const { x, y } = game.player;
  const ahead = bridges(game).filter((topple) => toppleSpan(topple).to > x);
  const near = ahead
    .flatMap((topple) => standingShores(topple).filter((shore) => !isBehindHim(topple, shore, x)))
    .filter((shore) => Math.abs(shore.x - x) < VIEW_WIDTH && shore.y > y - OVERHEAD)
    .filter((shore) => !leftUp.has(shore))
    .sort((first, second) => Math.abs(first.x - x) - Math.abs(second.x - x));

  return near[0] ?? null;
}

export function toppleComing(game) {
  return bridges(game).find((topple) => COMING_DOWN.has(topple.state)) ?? null;
}
