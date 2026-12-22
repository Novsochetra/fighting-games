import { checkGame } from '../parties/checks.js';

export function createArenaReads({ rooms, games }) {
  return {
    '/api/arena/status': (searchParams) =>
      rooms.countsOf(checkGame(searchParams.get('game'), games)),
  };
}
