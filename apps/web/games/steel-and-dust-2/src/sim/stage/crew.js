import { heroNear } from '../coop/heroes.js';
import { missionOf } from './mission.js';

// on a road with a crew of its own each raider's idle and walk start on another frame than the last
// one's (`phase`, enemy-animation.js), so that two alike never breathe or step in time. Its moves are
// timed as the road says (`timelines`)
export function joinCrew(game, raider) {
  const { crew } = missionOf(game);
  if (crew) {
    raider.phase = game.stage.crewCame ?? 0;
    game.stage.crewCame = raider.phase + 1;
    raider.timelines = crew.timelines;
  }
}

// on a road that asks (`crew.divesApart`) two divers never leave the water or the ground together:
// false until that many ticks have passed since the last one left
export function claimLeap(game, def) {
  const apart = def.dives && missionOf(game).crew?.divesApart;
  if (!apart) {
    return true;
  }

  if (game.tickCount - (game.stage.divedAt ?? -Infinity) < apart) {
    return false;
  }

  game.stage.divedAt = game.tickCount;

  return true;
}

// whom a raider watches before he strikes or takes a perch: one of a road's own crew watches the hero
// he is after, any other only the first of two
export const heroFaced = (game, raider) =>
  missionOf(game).crew ? heroNear(game, raider.x) : game.player;
