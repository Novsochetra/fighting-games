import { endMove } from '../fighters/actions.js';

// so far under the deck he cannot come down on it any more
const UNDER = 2;

// a raider whose leap ends beside the raft goes into the lake head over heels: the landing of his leap
// would show him standing on the water
export function tumbleIn(game, raft) {
  const missed = game.fighters.filter(
    ({ side, state, vy, y }) =>
      side === 'enemy' && state === 'attack' && vy > 0 && y > raft.y + UNDER,
  );
  for (const raider of missed) {
    endMove(game, raider);
    raider.state = 'juggle';
  }
}
