import { DIFFICULTIES, difficultyOf } from '../../data/difficulty.js';
import { rankRun } from '../../data/leaderboard.js';
import { missionPlace } from '../../data/missions/road.js';

function runEntry(game, cleared) {
  const { score, missionIndex, playTime, settings } = game;

  return {
    score,
    mission: missionPlace(missionIndex),
    hero: settings.hero,
    difficulty: DIFFICULTIES.indexOf(difficultyOf(settings)),
    time: playTime,
    cleared,
    at: game.io.now(),
  };
}

// a run ends at its last fall or with the last boss: nothing is left to continue, and its score
// goes on the leaderboard; training tools can fill the ULT bar at will, so their runs stay off it.
// The board is for one hero, so a run for two stays off it too, and keeps the saved run for one
export function endRun(game, cleared) {
  if (game.coop) {
    game.lastRun = null;
    return;
  }

  game.checkpoint = null;
  game.io.saveRun(null);
  game.lastRun = null;
  if (game.score <= 0 || game.settings.training) {
    return;
  }

  game.lastRun = runEntry(game, cleared);
  game.leaderboard = rankRun(game.leaderboard, game.lastRun);
  game.io.saveLeaderboard(game.leaderboard);
}
