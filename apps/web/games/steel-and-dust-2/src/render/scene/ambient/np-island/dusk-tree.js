import { activeEnd } from '../../../../data/moves/define-move.js';
import { clamp } from '../../../../lib/math.js';
import { drawFx } from '../fx-sprite.js';

const EASES = 24;

// how far the False Naga has drawn the light out of noon, 0 to 1 (render/fighters/false-naga-overload.js)
export function duskShare(boss) {
  const { move } = boss ?? {};
  if (!move?.columns) {
    return 0;
  }

  return clamp(Math.min(boss.moveTime, activeEnd(move) - boss.moveTime) / EASES, 0, 1);
}

// the great tree is as dark as a hero in the clothes of the road: in that dusk its trunk is paler and
// cooler behind him, or he is lost there
export function drawDuskTree(painter, { effect, game, cameraX, sprites }) {
  const share = duskShare(game?.boss);
  if (share > 0) {
    const { name, x, y } = effect;
    drawFx(painter, sprites, name, { x: x - cameraX, y, alpha: share, blend: 'source-over' });
  }
}
