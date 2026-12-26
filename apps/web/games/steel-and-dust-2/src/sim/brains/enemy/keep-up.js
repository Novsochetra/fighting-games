import { screenEdges } from '../../fighters/arena-bounds.js';
import { missionOf } from '../../stage/mission.js';
import { entryX, isBarred } from '../../stage/entry-spots.js';
import { groundAt } from '../../stage/terrain.js';

// on a road that asks (`crew.keepsUp`) a raider walking in is never left further off the screen than
// that, or a hero who runs on finds nobody: unseen, he is set at an open edge, the one ahead first
export function keepUp(game, raider) {
  const { keepsUp } = missionOf(game).crew ?? {};
  const { left, right } = screenEdges(game);
  if (keepsUp === undefined || Math.max(left - raider.x, raider.x - right) <= keepsUp) {
    return;
  }

  const ahead = raider.x < left ? 1 : -1;
  const side = [ahead, -ahead].find((one) => !isBarred(game, one));
  if (side !== undefined) {
    const x = entryX(game, side);
    Object.assign(raider, { x, y: groundAt(game.terrain, x) });
  }
}
