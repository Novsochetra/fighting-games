import { VIEW_WIDTH } from '../../config.js';
import { WING_SHADOW } from '../../data/wing-shadow.js';
import { wingShadowShare } from '../../sim/stage/wing-shadow.js';
import { drawFx } from './ambient/fx-sprite.js';

// from the right edge to the left over everything there is: once upright, on the wall and whoever is
// before it, and once lying on the water
export function drawWingShadow(painter, { game, backdrop, cameraX }) {
  const share = wingShadowShare(game);
  if (share === null) {
    return;
  }

  const fx = backdrop?.zoneScenes?.fx;
  for (const { name, top, alpha } of WING_SHADOW.prints) {
    const width = fx?.[name]?.image.width ?? 0;
    const x = cameraX + VIEW_WIDTH - share * (VIEW_WIDTH + width);
    drawFx(painter, fx, name, { x, y: top, blend: 'source-over', alpha });
  }
}
