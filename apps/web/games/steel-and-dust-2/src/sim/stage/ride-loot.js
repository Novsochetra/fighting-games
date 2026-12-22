import { leadHero } from '../coop/heroes.js';
import { collectPiece } from '../items/loot-collect.js';
import { updateLoot } from '../items/loot.js';

// the heroes stand among it, and it would be left lying over the hole the carrier leaves
export function gatherAboard(game, { x, width }) {
  for (const piece of game.loot.filter((each) => each.x >= x && each.x <= x + width)) {
    collectPiece(game, piece, leadHero(game));
  }
}

// the rest stays with the zone left, inside the screen that zone was left on: the camera is over the
// zone ahead already
export function settleLoot(game, { from }) {
  const { camera } = game;
  game.camera = { ...camera, x: from.cameraX };
  updateLoot(game);
  game.camera = camera;
}

export function leaveLoot(game, { to }) {
  const ahead = ({ x }) => x >= to.cameraX;
  game.loot = game.loot.filter(ahead);
  game.chests = game.chests.filter(ahead);
}
